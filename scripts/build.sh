#!/usr/bin/env bash

set -euo pipefail

# Build wheel and sdist artifacts into ./dist
python -m build --no-isolation "$@"
