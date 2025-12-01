# Repository Guidelines

## Project Structure & Module Organization
- `.specify/templates/` canonical templates for spec/plan/tasks/checklist/agent files; change defaults here.
- `.specify/scripts/bash/` Spec-Driven helpers (feature creation, plan setup, prerequisite checks, agent updates); use these entrypoints.
- `.specify/memory/constitution.md` project principles; keep templates and prompts aligned with it.
- `.codex/prompts/` Codex CLI prompt packs (speckit.*); sync with templates when editing either side.
- `specs/###-feature-name/` per-feature home: `spec.md`, `plan.md`, `tasks.md`, optional `research.md`, `data-model.md`, `contracts/`, `quickstart.md`.
- Repo configs: `.editorconfig`, `.gitattributes`, `.gitignore`.

## Build, Test, and Development Commands
- Create a feature scaffold: `./.specify/scripts/bash/create-new-feature.sh "Add user auth" --short-name user-auth` (enforces numbered naming).
- Prepare plan file: `./.specify/scripts/bash/setup-plan.sh --json` (copies the plan template into the active feature directory).
- Validate prerequisites: `./.specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks` (fails fast if plan/tasks are missing).
- Refresh agent instructions: `./.specify/scripts/bash/update-agent-context.sh codex` (or another agent name) to sync AGENTS.md and other agent files with the current plan.
- Shell hygiene: run `bash -n <script>` and, if available, `shellcheck <script>` before committing script changes.

## Coding Style & Naming Conventions
- Default: UTF-8, LF endings, final newline, trim trailing whitespace; 2-space indent; Markdown keeps trailing spaces and uses 160-column guidance.
- Shell scripts: POSIX/Bash style with `function_next_line=true`; prefer small, composable helpers in `.specify/scripts/bash/`.
- Feature branches and spec directories start with `NNN-short-name` (e.g., `004-feature-x`).
- Replace template placeholders fully when instantiating a feature—no TODOs left in generated artifacts.

## Testing Guidelines
- No repo-wide test suite; validate workflow scripts via the commands above plus static checks (`bash -n`, `shellcheck`).
- For features, ensure `tasks.md` groups tasks by user story, marks parallel-safe tasks with `[P]`, and adds test tasks only if the spec requests them.
- Run `check-prerequisites.sh --require-tasks` before implementation steps to catch missing artifacts early.

## Commit & Pull Request Guidelines
- Use concise, imperative commit messages; include the feature number when applicable (e.g., `004: add plan template fields`).
- In PRs, describe purpose, list touched artifacts (templates/prompts/scripts), note commands run (prereq checks, shell lint), and call out any remaining placeholders or constitution changes.
- Link related issues/feature branches; add screenshots/snippets only when they clarify template or prompt changes.

## Active Technologies
- Python 3.11 + argparse (stdlib), ldap3 for AD queries with nested group resolution, gssapi/kerberos auth via system keytab or ticket cache, subprocess for local group commands, pathlib/typing. (001-ad-group-sync)
- Local configuration file (e.g., YAML/JSON) for saved mappings; no DB. (001-ad-group-sync)
- Python 3.11+ (existing CLI); Markdown docs with mermaid diagrams. + Markdown, mermaid (rendered by GitHub/MD viewers); existing runtime deps (ldap3, gssapi, kerberos, pyyaml). (003-docs-refresh)
- Docs in repo (`README.md`, `docs/`). (003-docs-refresh)

## Recent Changes
- 001-ad-group-sync: Added Python 3.11 + argparse (stdlib), ldap3 for AD queries with nested group resolution, gssapi/kerberos auth via system keytab or ticket cache, subprocess for local group commands, pathlib/typing.
