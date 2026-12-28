#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
if [[ ! -x .venv-foundation/bin/python ]]; then
  uv venv --python "$(cat .python-version)" .venv-foundation
fi
uv pip sync --python .venv-foundation/bin/python --require-hashes requirements.lock
uv pip check --python .venv-foundation/bin/python
