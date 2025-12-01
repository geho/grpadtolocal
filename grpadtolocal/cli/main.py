import argparse
import logging
import sys
from typing import List, Optional

from grpadtolocal.ad.auth import AuthenticationError, build_connection
from grpadtolocal.ad.client import fetch_group_members
from grpadtolocal.config.io import load_config, save_config
from grpadtolocal.sync.apply import apply_sync, build_commands, desired_members_with_extras
from grpadtolocal.sync.local_groups import get_group_members
from grpadtolocal.sync.preview import render_commands
from grpadtolocal.utils.lock import FileLock, LockAcquisitionError

from grpadtolocal.utils.logging import setup_logging


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Sync AD group members to a local group (apply or preview).")
    parser.add_argument("--sources", "-s", nargs="+", required=True, help="One or more AD group identifiers (CN or DN).")
    parser.add_argument("--target", "-t", required=True, help="Target local group to sync.")
    parser.add_argument(
        "--mode",
        choices=["preview", "apply"],
        default="preview",
        help="Preview outputs commands; apply makes changes (default: preview).",
    )
    parser.add_argument("--extra-user", "-e", action="append", default=[], help="Additional users to always include.")
    parser.add_argument("--config", "-c", help="Path to config file to load settings.")
    parser.add_argument(
        "--save-config",
        action="store_true",
        help="Save current arguments to the config file specified by --config (or default).",
    )
    parser.add_argument(
        "--kerberos-keytab",
        default="/etc/krb5.keytab",
        help="Path to Kerberos keytab (default: /etc/krb5.keytab).",
    )
    parser.add_argument("--lock-file", help="Path to lock file to prevent concurrent runs.")
    parser.add_argument(
        "--log-level",
        default="INFO",
        help="Logging level (e.g., DEBUG, INFO, WARNING). Default: INFO",
    )
    parser.add_argument("--server-uri", default="ldap://localhost", help="LDAP server URI (default: ldap://localhost).")
    parser.add_argument("--use-ssl", action="store_true", help="Use LDAPS for the server connection.")
    parser.add_argument("--timeout", type=int, default=30, help="Timeout in seconds for LDAP queries.")
    return parser.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)
    setup_logging(level=args.log_level)
    logger = logging.getLogger(__name__)
    logger.info("Parsed arguments", extra={"mode": args.mode, "sources": len(args.sources)})

    # Load configuration if provided
    if args.config:
        try:
            loaded = load_config(args.config)
            # Merge loaded config with CLI args (CLI takes precedence where provided)
            args.sources = args.sources or loaded.get("sources", [])
            args.target = args.target or loaded.get("target")
            args.extra_user = args.extra_user or loaded.get("extra_users", [])
            if not args.mode and loaded.get("mode"):
                args.mode = loaded["mode"]
            if not args.kerberos_keytab and loaded.get("kerberos_keytab"):
                args.kerberos_keytab = loaded["kerberos_keytab"]
            if loaded.get("lock_file") and not args.lock_file:
                args.lock_file = loaded["lock_file"]
        except Exception as exc:
            logger.error("Failed to load config: %s", exc)
            return 1

    if args.save_config:
        config_data = {
            "sources": args.sources,
            "target": args.target,
            "extra_users": args.extra_user,
            "mode": args.mode,
            "kerberos_keytab": args.kerberos_keytab,
            "lock_file": args.lock_file,
        }
        try:
            if not args.config:
                logger.error("Cannot save config without --config path")
                return 1
            save_config(config_data, args.config)
            logger.info("Saved configuration to %s", args.config)
        except Exception as exc:
            logger.error("Failed to save config: %s", exc)
            return 1

    if not args.sources or not args.target:
        logger.error("Sources and target group are required (via CLI or config)")
        return 1

    lock = None
    try:
        if args.lock_file:
            lock = FileLock(args.lock_file)
            lock.acquire()
    except LockAcquisitionError as exc:
        logger.error("Another sync is running or lock is held: %s", exc)
        return 4

    try:
        conn = build_connection(
            args.server_uri,
            use_ssl=args.use_ssl,
            keytab_path=args.kerberos_keytab,
            receive_timeout=args.timeout,
        )
    except AuthenticationError as exc:
        logger.error("Authentication failed: %s", exc)
        return 2
    except Exception as exc:  # pragma: no cover - unexpected auth errors
        logger.error("Failed to connect to LDAP: %s", exc)
        return 2

    try:
        desired = fetch_group_members(conn, args.sources)
        desired = desired_members_with_extras(desired, args.extra_user)

        current = get_group_members(args.target)
        to_add = desired - current
        to_remove = current - desired
        logger.info(
            "Computed membership diff",
            extra={"to_add": len(to_add), "to_remove": len(to_remove), "mode": args.mode},
        )

        if args.mode == "preview":
            commands = build_commands(args.target, to_add, to_remove)
            if not commands:
                logger.info("No changes required; preview has no commands")
                return 0
            for line in render_commands(commands):
                sys.stdout.write(line + "\n")
            return 0

        apply_sync(args.target, desired, extras=args.extra_user, runner=None)
        return 0
    except Exception as exc:
        logger.error("Sync failed: %s", exc)
        return 3
    finally:
        if lock:
            lock.release()


if __name__ == "__main__":
    raise SystemExit(main())
