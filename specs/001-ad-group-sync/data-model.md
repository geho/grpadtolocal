# Data Model: AD to Local Group Sync CLI

## Entities

### Source AD Group
- **Attributes**: name (CN), distinguished name, domain, members (user/group refs), nested flag.
- **Rules**: Must be resolvable in AD; nested groups expanded with loop detection.

### Target Local Group
- **Attributes**: name, existing members, system group id (gid), permission to modify.
- **Rules**: Must exist or be created; operations must be idempotent; no changes in preview mode.

### User Identity
- **Attributes**: username (sAMAccountName or local), domain (for AD), type (AD/local), status (active/disabled), source (group/extra).
- **Rules**: Must be valid on target host; duplicates deduplicated; disabled AD accounts excluded if detectable.

### Additional User List
- **Attributes**: list of User Identities flagged as always-include.
- **Rules**: Persisted in configuration; merged with AD-derived members.

### Sync Configuration
- **Attributes**: sources (list of Source AD Groups), target (Target Local Group), additional users, mode (preview/apply), scheduling details (cron hint), logging level, lock file path.
- **Rules**: Stored in external file; validated before use; must not contain secrets beyond references to keytab/ticket.

### Sync Run
- **Attributes**: timestamp, mode, computed desired members, diff (adds/removes), status, errors, emitted commands.
- **Rules**: Logs retained per run; apply mode uses same diff as preview; exit codes reflect success/failure.
