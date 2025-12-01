# Architecture Overview

## Modules

- **grpadtolocal.cli**: argparse entrypoint, configuration load/save, lock handling, dispatches preview/apply flows.
- **grpadtolocal.ad**: Kerberos/GSSAPI LDAP connection and nested group resolution.
- **grpadtolocal.sync**: Diffing, command rendering, and apply logic for local group membership.
- **grpadtolocal.config**: YAML/JSON config load/save helpers.
- **grpadtolocal.utils**: Logging setup and file lock utilities.

## Responsibilities and Boundaries

- CLI stays thin: parse args, load config, orchestrate sync; no business logic in argument parsing.
- AD access isolated in `grpadtolocal.ad` to avoid leaking LDAP concerns into sync code.
- Sync layer is idempotent and mode-aware (preview vs apply) with explicit command generation.
- Utils remain side-effect scoped (logging/lock) and do not own business state.

## Packaging Notes

- Console script `grpadtolocal` is defined in `pyproject.toml` and maps to `grpadtolocal.cli.main:main`.
- Wheel/sdist built via `scripts/build.sh` (uses `python -m build --no-isolation`).
