# Quickstart: Comprehensive Documentation Refresh

1. Review the spec (`specs/003-docs-refresh/spec.md`) and research (`research.md`) for scope and decisions (mermaid, krb5-config fallback).
2. Follow tasks in `specs/003-docs-refresh/tasks.md` in phase order:
   - Expand README (overview, install, quickstart, troubleshooting, links).
   - Populate docs/ (architecture, flows with mermaid + alt text, dependencies/versions, contributing, validation).
3. Validate docs:
   - Check links/anchors and mermaid rendering (`docs/validation.md` guidance).
   - Run README commands (preview/apply examples) against current CLI.
4. Build artifacts if needed for references: `scripts/build.sh` (dist/).
5. Update version/dependency references and Kerberos tooling note (`krb5-config` with `krb5-config.mit` fallback) in docs/dependencies.md and README links.
