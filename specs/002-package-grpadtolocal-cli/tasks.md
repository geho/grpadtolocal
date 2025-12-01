---

description: "Task list for Package grpadtolocal CLI for Pip Install"

---

# Tasks: Package grpadtolocal CLI for Pip Install

**Input**: Design documents from `/specs/002-package-grpadtolocal-cli/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Provide packaging/install contract tests and CLI smoke tests per user story. Write test tasks before implementation tasks within each story.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- Single project: `grpadtolocal/`, `tests/`, packaging files at repository root

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Ensure packaging toolchain and dependencies are ready.

- [X] T001 Verify packaging toolchain availability (python3.11, pip, build module) and record versions in specs/002-package-grpadtolocal-cli/research.md
- [X] T002 Align dependency sources by reviewing and updating root requirements.txt to match runtime deps for packaging

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Establish packaging metadata and code layout needed by all stories.

- [X] T003 Create pyproject.toml with package metadata (name `grpadtolocal`, version, license, authors, dependencies) and console_scripts stub
- [X] T004 Restructure source into installable package namespace under grpadtolocal/ (move modules from src/cli, src/ad, src/sync, src/config, src/utils) and add grpadtolocal/__init__.py
- [X] T005 Update code imports to new grpadtolocal.* package paths across grpadtolocal/cli/main.py, grpadtolocal/ad/*, grpadtolocal/sync/*, grpadtolocal/config/io.py, grpadtolocal/utils/*
- [X] T006 Update tests to import grpadtolocal package paths instead of src.*, covering tests/contract/, tests/integration/, tests/unit/
- [X] T007 Remove or deprecate old src/ package usage references (cleanup __pycache__ and adjust module path hints) in repository root

---

## Phase 3: User Story 1 - Installable package with CLI entrypoint (Priority: P1) 🎯 MVP

**Goal**: Make `grpadtolocal` installable via pip with console command on PATH.

**Independent Test**: Install built package into clean venv; run `grpadtolocal --help` and confirm exit code 0 and metadata availability.

### Tests for User Story 1

- [X] T008 [P] [US1] Add packaging/install smoke test that builds wheel and pip-installs into temp venv, then asserts `grpadtolocal --help` works in tests/packaging/test_install.py

### Implementation for User Story 1

- [X] T009 [US1] Finalize console_scripts entrypoint mapping grpadtolocal to grpadtolocal.cli.main:main in pyproject.toml
- [X] T010 [US1] Document install/uninstall steps (system and user installs, PATH notes) in specs/002-package-grpadtolocal-cli/quickstart.md

**Checkpoint**: User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Run existing sync CLI via installed command (Priority: P2)

**Goal**: Preserve current CLI behavior through packaged entrypoint.

**Independent Test**: Run packaged `grpadtolocal` with mocked AD/local dependencies; verify help, preview/apply outputs, and exit codes match contract.

### Tests for User Story 2

- [X] T011 [P] [US2] Add contract test covering `grpadtolocal --help` and exit codes after install in tests/contract/test_cli_entrypoint.py
- [X] T012 [P] [US2] Add integration test for packaged preview mode with mocks to ensure command outputs expected instructions and no system changes in tests/integration/test_cli_packaged.py

### Implementation for User Story 2

- [X] T013 [US2] Ensure grpadtolocal/cli/main.py preserves existing flags/exit codes and uses packaged imports; update any path-sensitive logic

**Checkpoint**: User Story 2 should be fully functional and testable independently

---

## Phase 5: User Story 3 - Build distributable artifacts for delivery (Priority: P3)

**Goal**: Produce wheel/sdist artifacts that can be shared and installed without repository context.

**Independent Test**: Build artifacts and install them on clean hosts, verifying metadata completeness and CLI functionality.

### Tests for User Story 3

- [X] T014 [P] [US3] Add artifact inspection test to verify wheel/sdist contents (metadata, LICENSE, README inclusion) in tests/packaging/test_artifact_contents.py

### Implementation for User Story 3

- [X] T015 [US3] Add build command guidance (e.g., python -m build) and produce dist/ artifacts; script if needed in scripts/build.sh or Makefile
- [X] T016 [US3] Document artifact distribution/consumption steps (internal index or file share) in specs/002-package-grpadtolocal-cli/quickstart.md

**Checkpoint**: User Story 3 should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Quality and documentation alignment across the package.

- [X] T017 [P] Run formatting/lint on packaging files and updated modules (pyproject.toml, grpadtolocal/*, tests/packaging/*)
- [X] T018 [P] Update top-level README or specs/002-package-grpadtolocal-cli/plan.md with packaging decisions and versioning notes

---

## Dependencies & Execution Order

- Complete Setup (Phase 1) → Foundational (Phase 2) before any user story work.
- User stories proceed in priority order (US1 → US2 → US3), each independently testable.
- Polish tasks run after user stories.

## Parallel Opportunities

- [P] tasks in tests/packaging and tests/contract can run in parallel after foundational import updates.
- Documentation tasks can proceed in parallel once packaging metadata is stable.

## Implementation Strategy

1. Finish Foundational tasks to establish package namespace and metadata.
2. Deliver MVP with US1 (installable package + console script) and validate via smoke test.
3. Add US2 behavior verification to ensure packaged CLI parity.
4. Produce distributable artifacts and documentation for US3.
5. Polish with lint/format and doc updates.
