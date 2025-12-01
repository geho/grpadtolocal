# grpadtolocal

CLI utility to synchronize Active Directory group membership to local groups, with apply and preview modes, Kerberos/GSSAPI auth, and cron-friendly configuration. Installs a console script `grpadtolocal` via pip for easy invocation.

## Overview

- Sync one or more AD groups (with nested membership) to a local group
- Preview mode outputs commands; apply mode executes changes
- Kerberos/GSSAPI authentication preferred; supports additional always-include users
- Cron-friendly with locking and config file support

## Installation

Use an existing wheel or sdist (from `dist/` or an internal index):
```bash
python -m pip install grpadtolocal-0.1.0-py3-none-any.whl  # adjust filename/path
# or
python -m pip install grpadtolocal-0.1.0.tar.gz
```

User-level install if system-wide is restricted:
```bash
python -m pip install --user grpadtolocal-0.1.0-py3-none-any.whl
```
Ensure your user-level bin (e.g., `~/.local/bin`) is on `PATH`.

## Quickstart

Preview changes (no system modifications):
```bash
grpadtolocal --mode preview \
  --sources "CN=TeamA,OU=Groups,DC=example,DC=com" \
  --target localgroup \
  --extra-user localadmin
```

Apply changes (requires appropriate permissions):
```bash
grpadtolocal --mode apply \
  --sources "CN=TeamA,OU=Groups,DC=example,DC=com" \
  --target localgroup \
  --extra-user localadmin
```

Save and reuse a config:
```bash
grpadtolocal --save-config --config config/ad_sync.yaml \
  --sources "CN=TeamA,OU=Groups,DC=example,DC=com" \
  --target localgroup \
  --mode preview

grpadtolocal --config config/ad_sync.yaml --mode apply
```

## Usage Notes

- Flags include `--sources`, `--target`, `--mode preview|apply`, `--extra-user`, `--config`, `--save-config`, `--kerberos-keytab`, `--lock-file`, `--log-level`, `--timeout`, `--use-ssl`.
- Preview mode emits commands (`groupadd`, `usermod`, `gpasswd`) without changing the system.
- Apply mode executes the same commands; ensure appropriate privileges.
- If Kerberos keytab/tickets are missing or inaccessible, auth will fail; check system keytab or run `kinit`.

## Troubleshooting

- PATH issues: ensure `python -m pip install --user ...` bin directory is on PATH (e.g., add `~/.local/bin`).
- Kerberos errors: confirm `krb5-config`/keytab access and time sync; verify host joined to domain.
- Permissions: apply mode needs rights to modify local groups; use sudo or run as appropriate user.
- Dependencies: see docs/dependencies.md for tested versions. If building `kerberos` fails because `krb5-config` is missing, use `krb5-config.mit` or add a symlink so `krb5-config` resolves in PATH.

## Documentation

- Developer and extended docs live in `docs/`:
  - Architecture: `docs/architecture.md`
  - Flows and diagrams: `docs/flows.md`
  - Dependencies and versions: `docs/dependencies.md`
  - Contributing/testing: `docs/contributing.md`
  - Validation checklist: `docs/validation.md`

## License

MIT (see LICENSE)
