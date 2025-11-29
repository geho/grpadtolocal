# Quickstart: AD to Local Group Sync CLI

## Prerequisites
- Linux host joined to AD with access to `/etc/krb5.keytab` or valid ticket cache.
- Python 3.11 available.
- Network reachability to AD LDAP endpoints.
- Local privilege to read AD groups and modify target local groups.

## Setup
1. Install Python dependencies (ldap3, gssapi/kerberos, pytest for tests).
2. Ensure `/etc/krb5.keytab` is readable by the running user or obtain a Kerberos ticket (`kinit`).
3. Create a config file if desired (e.g., `config/ad_sync.yaml`) containing sources, target, and extra users.

## Running the CLI
- Preview changes (no system modifications):
  ```bash
  python -m src.cli.main --mode preview --sources "CN=TeamA,OU=Groups,DC=example,DC=com" --target localgroup --extra-user localadmin
  ```
- Apply changes:
  ```bash
  python -m src.cli.main --mode apply --sources "CN=TeamA,OU=Groups,DC=example,DC=com" --target localgroup --extra-user localadmin
  ```
- Use saved configuration:
  ```bash
  python -m src.cli.main --config config/ad_sync.yaml --mode apply
  ```
- Override keytab path if needed:
  ```bash
  python -m src.cli.main --kerberos-keytab /path/to/keytab --mode preview --sources TeamA --target localgroup
  ```

## Scheduling with cron
Example cron entry (runs hourly using config and default keytab):
```
0 * * * * /usr/bin/python3 -m src.cli.main --config /opt/ad-sync/config.yaml --mode apply --lock-file /var/lock/ad-sync.lock >> /var/log/ad-sync.log 2>&1
```

### Config file example (YAML)
```yaml
sources:
  - "CN=TeamA,OU=Groups,DC=example,DC=com"
target: "localgroup"
extra_users:
  - "localadmin"
mode: "apply"
kerberos_keytab: "/etc/krb5.keytab"
lock_file: "/var/lock/ad-sync.lock"
```

### CLI help reminders
- Use `--save-config --config path/to/file.yaml` to write current args to a config file.
- Use `--lock-file` to prevent concurrent runs (exit code 4 if lock is held).
- Preview mode (`--mode preview`) prints intended commands; apply mode executes changes.

## Expected outputs
- Preview: lists commands required (group creation if needed, adds/removes) and a summary of differences.
- Apply: logs actions taken and exit status (0 success/no-op, non-zero on failure categories).

## Troubleshooting
- Authentication errors: confirm keytab readability or run `kinit`; verify host clock/time sync.
- Missing groups: ensure AD group names/DNs are correct and target local group exists or can be created.
- Concurrency: if a lock exists, wait or remove stale lock only after confirming no active run.
