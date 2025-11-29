# Research: AD to Local Group Sync CLI

## AD access and authentication
- **Decision**: Use `ldap3` with GSSAPI (python-gssapi/kerberos) binding, defaulting to `/etc/krb5.keytab` via system krb5 config and falling back to ticket cache if available.
- **Rationale**: Aligns with requirement to prefer Kerberos/keytab, avoids embedding credentials, and leverages host join configuration.
- **Alternatives considered**: Plain LDAP with username/password (rejected: weaker security, credential handling burden); SASL NTLM (rejected: less standard in Linux AD joins); custom `ldapsearch` subprocess (rejected: harder to control errors and paging).

## Nested group membership resolution
- **Decision**: Query AD with recursive member expansion using `memberOf`/`member` traversal in code with loop detection; support multiple source groups and deduplicate users.
- **Rationale**: Ensures accurate effective membership when AD groups are nested, meeting requirement for nested groups.
- **Alternatives considered**: Rely on AD server-side recursive query controls only (rejected: inconsistent support); ignore nesting (rejected: violates requirement).

## Preview vs apply behavior
- **Decision**: Provide a preview mode that outputs the exact local commands to run (e.g., `groupadd`, `usermod -a -G`, `gpasswd -d`) and exits without changes; apply mode executes the same operations with clear logging and exit codes.
- **Rationale**: Meets requirement to output commands instead of modifying state, and keeps apply/preview paths aligned.
- **Alternatives considered**: Diff-only textual summary (rejected: less actionable); direct file edits of `/etc/group` (rejected: riskier and harder to audit).

## Scheduling and configuration
- **Decision**: Support loading/saving a config file (YAML/JSON) with sources, target group, extra users, and mode; document cron invocation using that config and include a simple lock (PID/file) to prevent concurrent runs.
- **Rationale**: Enables unattended cron runs while preventing overlapping executions and keeping credentials external.
- **Alternatives considered**: Embedding schedule in the tool (rejected: cron already available); no locking (rejected: risk of concurrent local group mutation).

## Additional users handling
- **Decision**: Accept additional users from AD or local as an explicit list; include them in the computed desired state and preserve them across syncs.
- **Rationale**: Satisfies requirement to add extra users beyond AD groups and keeps intent explicit.
- **Alternatives considered**: Manual post-sync edits (rejected: brittle and manual); storing extras in AD only (rejected: not always feasible).
