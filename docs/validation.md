# Documentation Validation

- **Links/anchors**: verify internal anchors and cross-links between README.md and docs/\*.md.
- **Mermaid**: open docs/flows.md in a mermaid-capable viewer (e.g., GitHub) and confirm diagrams render; fall back to text summaries when unsupported.
- **Commands**: run README quickstart examples (`grpadtolocal --help`, preview/apply examples) to ensure they match current CLI behavior.
- **Artifacts**: confirm referenced dist artifacts exist after running `scripts/build.sh`.
