# Flows and Diagrams

## Program Flow (CLI to Apply/Preview)

```mermaid
flowchart TD
    A["CLI args / config"] --> B{Mode?}
    B -->|preview| C["Compute desired members"]
    B -->|apply| C
    C --> D["Diff with local group"]
    D -->|preview| E["Render commands"]
    D -->|apply| F["Execute commands"]
    E --> G["Stdout commands"]
    F --> H["Local group updated"]
```

Alt text: CLI reads args/config, computes desired members, diffs with local groups, renders commands in preview or executes them in apply.

## Data & Config Flow

```mermaid
flowchart LR
    Config["Config file (YAML/JSON)"] --> CLI
    CLI --> LDAP["(AD/LDAP)"]
    LDAP --> Members["Expanded membership set"]
    CLI --> Extras["Additional users"]
    Members --> Diff
    Extras --> Diff
    Local["Local group state"] --> Diff
    Diff --> Commands
    Commands -->|apply| Local
    Commands -->|preview| User
```

Alt text: CLI loads config and extras, fetches AD members, diffs against local group state, then outputs or applies commands.

## Dependency Layout

```mermaid
graph TD
    CLI["grpadtolocal.cli"] --> AD["grpadtolocal.ad"]
    CLI --> Sync["grpadtolocal.sync"]
    CLI --> Config["grpadtolocal.config"]
    Sync --> Utils["grpadtolocal.utils"]
    AD --> Utils
    CLI --> Utils
```

Alt text: CLI orchestrates AD, sync, and config modules; sync and AD rely on shared utilities.
