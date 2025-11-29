# CLI Contract: AD to Local Group Sync

## Command: `ad-to-local-sync`

### Modes
- `--mode preview` (default): Print commands to achieve desired state; no local changes.
- `--mode apply`: Execute changes on local groups.

### Required arguments
- `--sources / -s`: One or more AD group identifiers (CN or DN).
- `--target / -t`: Target local group name.

### Optional arguments
- `--extra-user / -e`: Additional users (AD or local) to always include; repeatable.
- `--config / -c`: Path to config file to load settings.
- `--save-config`: Save current arguments to config file (default path or provided via `--config`).
- `--kerberos-keytab`: Override path to keytab (default `/etc/krb5.keytab` if available).
- `--lock-file`: Path for run lock (prevents concurrent runs).
- `--log-level`: Logging verbosity (e.g., info, debug).
- `--timeout`: Optional timeout for AD queries.

### Behavior
- Resolves nested AD groups into flat membership set with deduplication.
- Uses Kerberos/GSSAPI with keytab by default; falls back to ticket cache if no keytab.
- Preview mode emits `groupadd` (if needed), `usermod -a -G`, and `gpasswd -d` commands for adds/removes.
- Apply mode executes the same operations and logs results; no changes when errors occur before apply.
- Exit codes: `0` success/no changes, `1` user error (missing args/validation), `2` authentication/AD failure, `3` local apply failure, `4` lock contention.

### Outputs
- Structured log lines summarizing auth, fetch, diff, and apply steps.
- Preview: actionable command list plus summary of adds/removes.
- Apply: summary of actions taken and any skipped items with reasons.
