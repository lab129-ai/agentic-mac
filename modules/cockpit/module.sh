# shellcheck shell=bash
# cr: an agent with its own worktree and ports in one step, and all agents on one screen.

pitch() { say "cr new starts an agent with its own copy of the project and its own ports, in one line. Hyper D shows all of them."; }
try_it() { say "cr new try-it "Say hello", then Hyper D."; }

steps() {
  local name
  package formula uv
  for name in cr open-cockpit; do
    own_file "$REPO/modules/cockpit/bin/$name" "$OURS/bin/$name" executable
  done
  for name in cr-hq.py cr-hq.py.lock; do
    own_file "$REPO/modules/cockpit/bin/$name" "$OURS/bin/$name"
  done
  if [ "$MODE" = plan ]; then say "        The first start of cr hq downloads Textual, a library for screens in the terminal"; fi
  if [ "$MODE" != check ] && [ ! -x "$OURS/bin/next-agent" ]; then say "        needs the module agents"; fi
}

by_hand() { hand "test: open a project, then Hyper D"; }
