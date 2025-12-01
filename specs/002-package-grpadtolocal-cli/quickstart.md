# Quickstart: Package grpadtolocal CLI for Pip Install

## Prerequisites
- Python 3.11+ with `pip`
- Packaging tools: `build` (install via `python -m pip install build` if missing)
- Permissions to create virtual environments or install user/system packages

## Install the CLI from a built artifact
```bash
# From a wheel
python -m pip install dist/grpadtolocal-*.whl

# From a sdist
python -m pip install dist/grpadtolocal-*.tar.gz
```

Verify installation:
```bash
grpadtolocal --help
```

Uninstall:
```bash
python -m pip uninstall grpadtolocal
```

## Build artifacts (wheel and sdist)
```bash
python -m build  # outputs to dist/
ls dist/
```

Offline installation (copy artifacts to target host):
```bash
python -m pip install /path/to/grpadtolocal-*.whl
```

## Using the installed CLI
```bash
# Preview changes without modifying local groups
grpadtolocal --mode preview --sources "CN=TeamA,OU=Groups,DC=example,DC=com" --target localgroup

# Apply changes (requires appropriate permissions)
grpadtolocal --mode apply --sources "CN=TeamA,OU=Groups,DC=example,DC=com" --target localgroup
```

## PATH and permissions tips
- Prefer `pip install --user` if system-wide installs are restricted.
- Ensure the user-level bin directory (e.g., `~/.local/bin`) is on PATH so `grpadtolocal` is discoverable.
- If installing system-wide, use a virtual environment or appropriate privileges to avoid polluting system Python.
