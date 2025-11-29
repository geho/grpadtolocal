# Implementation Plan: AD to Local Group Sync CLI

**Branch**: `001-ad-group-sync` | **Date**: 2025-11-29 | **Spec**: specs/001-ad-group-sync/spec.md
**Input**: Feature specification from `/specs/001-ad-group-sync/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Build a Python 3 CLI that synchronizes one or more Active Directory groups (including nested membership) to a target local group. The tool must support apply and preview (command output) modes, be cron-friendly with stored configuration, honor additional users, prefer Kerberos/gssapi using `/etc/krb5.keytab` when available, and use argparse for interface.

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: Python 3.11  
**Primary Dependencies**: argparse (stdlib), ldap3 for AD queries with nested group resolution, gssapi/kerberos auth via system keytab or ticket cache, subprocess for local group commands, pathlib/typing.  
**Storage**: Local configuration file (e.g., YAML/JSON) for saved mappings; no DB.  
**Testing**: pytest with fixtures/mocks; integration tests using local mock data or stubbed LDAP; contract tests for CLI args/outputs.  
**Target Platform**: Linux hosts joined to AD with `/etc/krb5.keytab` and cron available.  
**Project Type**: single CLI utility.  
**Performance Goals**: Sync/preview up to ~1,000 users across 3 AD groups in <2 minutes on a standard host.  
**Constraints**: No network writes to AD; must avoid mutating local groups in preview; minimize privileges; avoid logging sensitive identity data.  
**Scale/Scope**: Tens of groups per host; low concurrency; single-node execution with cron scheduling.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- Code quality: Single CLI package with modules for AD access, diffing, and local apply; minimal deps (ldap3, gssapi). Enforce formatting/lint and document any deviations. ✅
- Testing: Unit tests for diff logic and CLI parsing; integration/contract tests for preview/apply flows with mocked LDAP/local commands; failing tests precede fixes. ✅
- UX consistency: argparse interface with consistent flags (`--sources`, `--target`, `--mode`, `--extra-user`), clear status messages, and quickstart updates for preview/apply/schedule. ✅
- Security: Use `/etc/krb5.keytab` or ticket cache; no secrets in code; validate inputs; least-privilege local mutations; dependency review for ldap3/gssapi. ✅
- Operational reliability: Structured logging for auth/fetch/diff/apply; dry-run rollback strategy (preview mode); clear exit codes; cron-safe behavior with locking to avoid concurrent runs. ✅

## Project Structure

### Documentation (this feature)

```text
specs/001-ad-group-sync/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)

```text
src/
├── cli/              # argparse entrypoint and command routing
├── ad/               # AD client, queries, nested group resolution
├── sync/             # diffing logic and apply/preview orchestration
├── config/           # load/save run configuration
└── utils/            # logging, locking, common helpers

tests/
├── unit/
├── integration/      # CLI end-to-end with mocked system/LDAP
└── contract/         # CLI argument/exit code contracts
```

**Structure Decision**: Single project layout under `src/` with supporting tests separated by type.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
