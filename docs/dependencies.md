# Dependencies and Versions

## Runtime Dependencies

| Package  | Purpose                    | Tested Version                                                                                                               |
| -------- | -------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| ldap3    | LDAP client for AD queries | 2.9.1                                                                                                                        |
| gssapi   | Kerberos/GSSAPI auth       | 1.9.0                                                                                                                        |
| kerberos | MIT Kerberos bindings      | 1.3.1 (build requires krb5-config/headers; if `krb5-config` is absent, use `krb5-config.mit` or symlink it as `krb5-config`) |
| pyyaml   | Config load/save           | 6.0.2                                                                                                                        |

## Tooling / Dev Dependencies

| Package | Purpose              | Tested Version |
| ------- | -------------------- | -------------- |
| build   | Wheel/sdist creation | 1.2.2          |
| pytest  | Tests                | 8.3.5          |

## Release and Version Notes

- Current package version: 0.1.0
- Artifacts: `dist/grpadtolocal-0.1.0-py3-none-any.whl`, `dist/grpadtolocal-0.1.0.tar.gz`
- Update guidance: when bumping runtime deps, rerun packaging tests and refresh this table; note if `kerberos` build prerequisites change.
