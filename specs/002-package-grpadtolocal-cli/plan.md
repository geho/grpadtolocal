# Implementation Plan: Package grpadtolocal CLI for Pip Install

**Branch**: `002-package-grpadtolocal-cli` | **Date**: 2025-12-01 | **Spec**: specs/002-package-grpadtolocal-cli/spec.md
**Input**: Feature specification from `/specs/002-package-grpadtolocal-cli/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Create a pip-installable package `grpadtolocal` that bundles the existing AD-to-local sync CLI and exposes a console script `grpadtolocal` on PATH. Provide build artifacts (wheel/sdist) and installation guidance that preserve current CLI behavior, options, and exit codes.

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: Python 3.11  
**Primary Dependencies**: Runtime: ldap3, gssapi/kerberos, argparse, subprocess, pathlib/typing. Packaging: setuptools/pyproject metadata, python -m build.  
**Storage**: None (package metadata only).  
**Testing**: pytest; packaging verification via python -m build and pip install of wheel/sdist in clean venv; contract tests for CLI entrypoint and exit codes.  
**Target Platform**: Linux hosts with Python/pip; supports user or system installs.  
**Project Type**: Single CLI package.  
**Performance Goals**: Build completes in <2 minutes; CLI help returns in <2 seconds post-install.  
**Constraints**: Preserve CLI contract; no network needed for tests beyond dependency installs; avoid embedding secrets or host-specific paths; offline install via built artifacts supported.  
**Scale/Scope**: One package with single console script; limited to existing codebase footprint.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- Code quality: Packaging adds pyproject metadata; keep minimal dependencies and reuse existing module boundaries. Run formatting/lint checks where applicable.
- Testing: Add packaging/install tests (build wheel/sdist, pip install into venv, CLI smoke/contract tests) before adjusting packaging code.
- UX consistency: Ensure console script maps to existing CLI; verify help text/exit codes unchanged; update quickstart/install notes.
- Security: No secrets in package; validate metadata; avoid executing network-dependent steps during install.
- Operational reliability: Build/installation scripts should fail fast with clear errors; document rollback/uninstall steps for installs.

## Project Structure

### Documentation (this feature)

```text
specs/002-package-grpadtolocal-cli/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```text
specs/002-package-grpadtolocal-cli/
  plan.md
  research.md
  data-model.md
  quickstart.md
  contracts/
  tasks.md

grpadtolocal/             # installable package
  cli/
  ad/
  sync/
  config/
  utils/

tests/
  contract/
  integration/
  unit/
  packaging/

pyproject.toml            # packaging metadata and console script
scripts/build.sh          # build helper for wheel/sdist
README/quickstart updates # installation guidance
```

**Structure Decision**: Single CLI package under `grpadtolocal/` with console script metadata at repo root; tests remain under `tests/` with added packaging coverage.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
