# Research: Comprehensive Documentation Refresh

## Documentation tooling and patterns
- **Decision**: Use Markdown with mermaid diagrams for architecture/flows; keep diagrams alongside text descriptions for accessibility.
- **Rationale**: Markdown is already in use; mermaid is widely supported in Git platforms and keeps diagrams versioned; text summaries ensure readability where diagrams are unsupported.
- **Alternatives considered**: External diagram tools (rejected: harder to version and automate); images only (rejected: accessibility and diff issues).

## Validation approach
- **Decision**: Validate docs via manual link/anchor checks, mermaid render in a supported viewer, and runnable command smoke checks.
- **Rationale**: Keeps docs trustworthy without heavy tooling; aligns with repository constraints.
- **Alternatives considered**: Automated link checkers in CI (not configured yet), external render services (not needed).

## README/quickstart structure
- **Decision**: Follow best-practice README structure: project overview, quickstart/install, usage, configuration, examples, troubleshooting, links to docs.
- **Rationale**: Guides new users from zero to running preview/apply; keeps entrypoint concise while linking to deeper docs.
- **Alternatives considered**: Single long README without sectioning (rejected: reduces scannability); docs-only with minimal README (rejected: weak first impression).

## Developer docs scope
- **Decision**: Add `docs/` with architecture overview, flows (program/data/config), dependencies, and contributing/testing guidance.
- **Rationale**: Supports maintainers with clear module boundaries and onboarding steps; diagrams help mental model; explicit dependency references keep releases aligned.
- **Alternatives considered**: Embed all dev info in README (rejected: bloats user-facing entrypoint).

## Versioning and dependencies in docs
- **Decision**: Include current package version, release notes/changelog entry, and tested dependency versions (ldap3, gssapi, kerberos, pyyaml, build) in docs/dependencies.md; link from README.
- **Rationale**: Keeps docs aligned with releases and platform expectations.
- **Alternatives considered**: Omit version info (rejected: harder to trust docs); inline all version info in README (rejected: clutter).
