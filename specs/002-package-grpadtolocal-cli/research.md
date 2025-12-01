# Research: Package grpadtolocal CLI for Pip Install

## Packaging toolchain status (2025-12-01)
- Python: `python3 --version` → 3.13.5 (target runtime planned for >=3.11)
- Pip: `python3 -m pip --version` → 25.1.1
- Build backend: `python3 -m build --version` → **missing module** (needs installation for packaging workflow)

## Notes
- Install `build` as a dev dependency to enable wheel/sdist creation (added to requirements/pyproject optional dev extras).
- Runtime dependencies remain ldap3, gssapi, kerberos, pyyaml; pytest for tests.
