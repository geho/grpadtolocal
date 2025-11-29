---

description: "Task list for AD to Local Group Sync CLI"

---

# Tasks: AD to Local Group Sync CLI

**Input**: Design documents from `/specs/001-ad-group-sync/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Provide automated coverage per user story (unit/contract/integration as appropriate). If a test is deferred, record the reason and expected completion phase.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- Single project: `src/`, `tests/` at repository root

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project layout directories per plan in src/ (cli, ad, sync, config, utils) and tests/ (unit, integration, contract)
- [X] T002 Add Python dependencies to requirements.txt for ldap3, gssapi/kerberos, pytest; document versions in specs/001-ad-group-sync/research.md if differing
- [X] T003 Add initial logging config helper in src/utils/logging.py with structured log setup stub

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Implement Kerberos/LDAP connection helper using /etc/krb5.keytab fallback to ticket cache in src/ad/auth.py
- [X] T005 Implement nested AD group fetch with loop detection in src/ad/groups.py
- [X] T006 Implement diff logic for desired vs current members with add/remove sets in src/sync/diff.py
- [X] T007 Implement local group inspection utility in src/sync/local_groups.py (read-only for now)
- [X] T008 Add configuration load/save helper (YAML/JSON) in src/config/io.py
- [X] T009 Implement CLI argument parser skeleton with argparse in src/cli/main.py (no business logic yet)
- [X] T010 Add lock utility to prevent concurrent runs in src/utils/lock.py
- [X] T011 Add base contract tests for CLI argument validation in tests/contract/test_cli_args.py
- [X] T004 Implement Kerberos/LDAP connection helper using /etc/krb5.keytab fallback to ticket cache in src/ad/auth.py
- [X] T005 Implement nested AD group fetch with loop detection in src/ad/groups.py
- [X] T006 Implement diff logic for desired vs current members with add/remove sets in src/sync/diff.py
- [X] T007 Implement local group inspection utility in src/sync/local_groups.py (read-only for now)
- [X] T008 Add configuration load/save helper (YAML/JSON) in src/config/io.py
- [X] T009 Implement CLI argument parser skeleton with argparse in src/cli/main.py (no business logic yet)
- [X] T010 Add lock utility to prevent concurrent runs in src/utils/lock.py
- [X] T011 Add base contract tests for CLI argument validation in tests/contract/test_cli_args.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Sync AD groups to local groups (Priority: P1) 🎯 MVP

**Goal**: Sync one or more AD groups (including nested) into a target local group, honoring additional users.

**Independent Test**: Run apply mode with mocked AD/local systems; verify local group membership matches AD plus extras.

### Tests for User Story 1 (MANDATORY unless spec explicitly defers with justification) ⚠️

- [X] T012 [P] [US1] Unit test nested group resolution and deduplication in tests/unit/test_ad_groups.py
- [X] T013 [P] [US1] Unit test diff calculation for adds/removes in tests/unit/test_diff.py
- [X] T014 [P] [US1] Integration test apply mode end-to-end with mocked AD/local commands in tests/integration/test_apply_mode.py

### Implementation for User Story 1

- [X] T015 [US1] Implement AD fetch pipeline using auth helper and nested resolution in src/ad/client.py
- [X] T016 [US1] Implement local group apply operations (add/remove users, create group if missing) in src/sync/apply.py
- [X] T017 [US1] Wire apply mode flow in src/cli/main.py to fetch AD members, merge extras, diff, and apply changes
- [X] T018 [US1] Ensure clear exit codes and error handling for auth/connect/permission failures in src/cli/main.py
- [X] T012 [P] [US1] Unit test nested group resolution and deduplication in tests/unit/test_ad_groups.py
- [X] T013 [P] [US1] Unit test diff calculation for adds/removes in tests/unit/test_diff.py
- [X] T014 [P] [US1] Integration test apply mode end-to-end with mocked AD/local commands in tests/integration/test_apply_mode.py
- [X] T015 [US1] Implement AD fetch pipeline using auth helper and nested resolution in src/ad/client.py
- [X] T016 [US1] Implement local group apply operations (add/remove users, create group if missing) in src/sync/apply.py
- [X] T017 [US1] Wire apply mode flow in src/cli/main.py to fetch AD members, merge extras, diff, and apply changes
- [X] T018 [US1] Ensure clear exit codes and error handling for auth/connect/permission failures in src/cli/main.py

**Checkpoint**: User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Preview sync changes (Priority: P2)

**Goal**: Preview the commands required to sync without modifying the system.

**Independent Test**: Run preview mode with mocked AD/local data; verify command output matches intended adds/removes and no state changes occur.

### Tests for User Story 2 (MANDATORY unless spec explicitly defers with justification) ⚠️

- [X] T019 [P] [US2] Contract test preview mode outputs add/remove commands with correct paths in tests/contract/test_preview_output.py
- [X] T020 [P] [US2] Integration test preview mode no-op on local groups in tests/integration/test_preview_mode.py

### Implementation for User Story 2

- [X] T021 [US2] Implement preview renderer emitting groupadd/usermod/gpasswd commands in src/sync/preview.py
- [X] T022 [US2] Wire preview mode flag handling and output formatting in src/cli/main.py

**Checkpoint**: User Story 2 should be fully functional and testable independently

---

## Phase 5: User Story 3 - Scheduled and configurable execution (Priority: P3)

**Goal**: Allow saved configurations and cron-friendly execution with locking.

**Independent Test**: Load config and run scheduled mode; verify stored mappings are applied and locking prevents overlap.

### Tests for User Story 3 (MANDATORY unless spec explicitly defers with justification) ⚠️

- [X] T023 [P] [US3] Unit test config load/save round-trip in tests/unit/test_config_io.py
- [X] T024 [P] [US3] Integration test scheduled/lock behavior with config-driven run in tests/integration/test_scheduled_run.py

### Implementation for User Story 3

- [X] T025 [US3] Implement config save/load integration with CLI flags in src/cli/main.py
- [X] T026 [US3] Add lock usage around runs (apply/preview) and emit proper exit on contention in src/utils/lock.py and src/cli/main.py
- [X] T027 [US3] Document cron usage and defaults in quickstart.md and help text in src/cli/main.py

**Checkpoint**: User Story 3 should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T028 [P] Documentation updates in specs/001-ad-group-sync/quickstart.md and README (if present)
- [X] T029 Code cleanup and refactoring across src/
- [X] T030 Performance optimization for LDAP queries and diff handling if needed
- [X] T031 [P] Additional unit tests for edge cases (expired tickets, invalid users) in tests/unit/test_edge_cases.py
- [X] T032 Security hardening (input validation, logging scrubbing) in src/
- [X] T033 UX consistency audit and copy review for user-facing flows in src/cli/main.py
- [X] T034 Observability verification (logs/metrics/health) for critical paths in src/utils/logging.py
- [X] T035 Run quickstart.md validation to ensure steps match CLI behavior

---

## Dependencies & Execution Order

### Phase Dependencies

- Setup (Phase 1): No dependencies - can start immediately
- Foundational (Phase 2): Depends on Setup completion - BLOCKS all user stories
- User Stories (Phase 3+): All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- Polish (Final Phase): Depends on all desired user stories being complete

### User Story Dependencies

- User Story 1 (P1): Can start after Foundational (Phase 2) - No dependencies on other stories
- User Story 2 (P2): Can start after Foundational (Phase 2) - Shares diff/fetch logic but can run after US1 completes apply path
- User Story 3 (P3): Can start after Foundational (Phase 2) - May leverage US1/US2 flows but uses config/locking independently

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for CLI argument validation in tests/contract/test_cli_args.py"
Task: "Unit test nested group resolution and deduplication in tests/unit/test_ad_groups.py"
Task: "Unit test diff calculation for adds/removes in tests/unit/test_diff.py"

# Launch all models for User Story 1 together:
Task: "Implement AD fetch pipeline using auth helper and nested resolution in src/ad/client.py"
Task: "Implement local group apply operations (add/remove users, create group if missing) in src/sync/apply.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
