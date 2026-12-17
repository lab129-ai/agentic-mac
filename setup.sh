#!/bin/bash
# Set up a Mac for working with several coding agents, driven from the keyboard.
#
#   ./setup.sh plan  [module ...]   show every change, change nothing
#   ./setup.sh apply module ...     make the changes; safe to run again
#   ./setup.sh check [module ...]   is everything in place?
#   ./setup.sh undo  [module ...]   put your files back
#
# Modules: base hyper windows launcher terminal agents cockpit
#
# Options for plan and apply:
#   --projects FOLDER   where your projects live (default: ~/Projects)
#   --replace           replace an existing AeroSpace config (a copy is kept)
#   --company-mac-ok    this Mac is managed by a company, and you may change it
#
# Runs with the bash that comes with macOS.
set -euo pipefail

REPO=$(cd "$(dirname "$0")" && pwd)
ALL="base hyper windows launcher terminal agents cockpit"
OURS="$HOME/.config/agentic-mac"        # everything that is only ours
STATE="$HOME/.local/state/agentic-mac"  # copies of your files, and the list of changes
HYPER_RULE="agentic-mac: Caps Lock is Hyper (Command, Control, Option and Shift together)"
MODE=${1:-}
MODULE=""
PROJECTS=""
REPLACE=""
COMPANY_OK=""
PROBLEMS=0

# shellcheck source=lib/steps.sh
. "$REPO/lib/steps.sh"
# shellcheck source=lib/undo.sh
. "$REPO/lib/undo.sh"

usage() { sed -n '2,/^# Runs/p' "$REPO/setup.sh" | sed 's/^# \{0,1\}//' | sed '$d'; }

case "$MODE" in
  plan | apply | check | undo) shift ;;
  "" | help | -h | --help) usage; exit 0 ;;
  *) usage >&2; exit 2 ;;
esac

modules=""
while [ $# -gt 0 ]; do
  case "$1" in
    --projects)
      [ $# -gt 1 ] || stop "--projects needs a folder"
      PROJECTS=$2
      shift
      ;;
    --replace) REPLACE=1 ;;
    --company-mac-ok) COMPANY_OK=1 ;;
    -*) stop "unknown option: $1" ;;
    *)
      case " $ALL " in
        *" $1 "*) modules="$modules $1" ;;
        *) stop "unknown module: $1. There are: $ALL" ;;
      esac
      ;;
  esac
  shift
done

[ "$(uname -s)" = Darwin ] || stop "this setup is for macOS"
[ "$(id -u)" != 0 ] || stop "run this as yourself, not as root"
if [ "$MODE" = apply ] && [ -z "$modules" ]; then stop "name a module: $ALL"; fi
[ -n "$modules" ] || modules=$ALL

if [ "$MODE" = undo ]; then
  undo "$modules"
  exit 0
fi

load_settings
if managed_mac; then
  if [ "$MODE" = plan ]; then
    say "This Mac is managed by a company (MDM). Ask whether you may change it. Then add --company-mac-ok."
  elif [ "$MODE" = apply ] && [ -z "$COMPANY_OK" ]; then
    stop "this Mac is managed by a company. Ask first, then run again with --company-mac-ok"
  fi
fi

for MODULE in $modules; do
  heading "$MODULE"
  # shellcheck disable=SC1090
  . "$REPO/modules/$MODULE/module.sh"
  if [ "$MODE" != check ]; then pitch; fi
  steps
  [ "$MODE" = check ] || by_hand
  if [ "$MODE" = apply ]; then
    say ""
    say "Done with $MODULE. Try it: $(try_it)"
  fi
done

if [ "$MODE" = check ] && [ "$PROBLEMS" -gt 0 ]; then
  say ""
  say "$PROBLEMS not in place. ./setup.sh plan shows what is missing."
  exit 1
fi
if [ "$MODE" = plan ]; then
  say ""
  say "Nothing was changed yet. Copies of your files would go to $(short "$STATE/backup"), and ./setup.sh undo puts everything back."
  say "Start with: ./setup.sh apply base"
fi
