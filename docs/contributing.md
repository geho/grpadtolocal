# Contributing and Local Workflow

## Prerequisites

- Python 3.11+ with pip; Kerberos dev tools (`krb5-config` and headers) required if rebuilding `kerberos`.
- Runtime deps: ldap3, gssapi, kerberos, pyyaml (see docs/dependencies.md).
- Optional: build/pytest installed.

## Setup

```bash
python -m pip install --break-system-packages -r requirements.txt  # or use venv with system site packages
# If kerberos build fails due to missing krb5-config, use krb5-config.mit or add a symlink named krb5-config into PATH.
```

Example symlink for kerberos build tools:

```bash
sudo ln -s /usr/bin/krb5-config.mit /usr/local/bin/krb5-config
```

## Running Tests

```bash
python -m pytest tests/packaging tests/contract/test_cli_entrypoint.py tests/integration/test_cli_packaged.py
```

## Building Artifacts

```bash
scripts/build.sh   # produces dist/*.whl and dist/*.tar.gz
```

## Documentation Updates

- Update README.md for user-facing changes; link to docs/ sections.
- Add or adjust mermaid diagrams in docs/flows.md; keep text summaries for accessibility.
- Update docs/dependencies.md and version info when bumping releases or dependencies.

## Style and Checks

- Markdown with 2-space indent where appropriate; keep headings consistent.
- Validate links/anchors and mermaid rendering (see docs/validation.md).
