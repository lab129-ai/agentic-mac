#!/bin/bash
# All checks. Changes nothing on this Mac.
set -euo pipefail
cd "$(dirname "$0")/.."
uvx --from shellcheck-py==0.11.0.1 shellcheck setup.sh lib/*.sh modules/*/module.sh modules/agents/bin/* modules/cockpit/bin/{cr,open-cockpit} \
  modules/launcher/scripts/*.sh exercises/*.sh tests/*.sh
zsh -n modules/terminal/shell.zsh
uvx ruff@0.17.6 check -q tests exercises modules
uvx ruff@0.17.6 format -q --check tests exercises modules
uv lock -q --check --script modules/cockpit/bin/cr-hq.py
uvx --with textual==8.2.8 pytest@9.0.2 -q -p no:cacheprovider tests "$@"
