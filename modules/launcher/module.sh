# shellcheck shell=bash
# Raycast with two scripts: Open Project and Kill Port.

pitch() { say "Cmd Space starts everything else. Hyper O opens any project by typing a few letters."; }
try_it() { say "Hyper O, type part of a project name, Enter."; }

steps() {
  local list
  if [ "$(uname -m)" = arm64 ]; then
    package cask raycast Raycast
  else
    hand "Raycast from Homebrew needs an Apple chip. Look at https://raycast.com for your Mac"
  fi
  list=$(mktemp)
  printf '%s\n' "$PROJECTS" >"$list"
  own_file "$list" "$OURS/projects"
  rm "$list"
  [ "$MODE" = check ] || say "        Your projects are in $(short "$PROJECTS")"
  if [ ! -d "$PROJECTS" ]; then hand "that folder does not exist yet. Create it, or choose another one with --projects"; fi
  own_file "$REPO/modules/launcher/scripts/open-project.sh" "$OURS/raycast/open-project.sh" executable
  own_file "$REPO/modules/launcher/scripts/kill-port.sh" "$OURS/raycast/kill-port.sh" executable
}

by_hand() {
  hand "System Settings, Keyboard, Keyboard Shortcuts, Spotlight: turn off \"Show Spotlight search\""
  hand "Raycast Settings: set the Raycast hotkey to Cmd Space. If there is a Hyper Key option, leave it off"
  hand "Raycast Settings, Script Commands: add the folder $(short "$OURS/raycast")"
  hand "Raycast hotkeys: Open Project = Hyper O, Clipboard History = Hyper V, Search Menu Items = Hyper Space"
  hand "recommended: the GitHub extension, My Pull Requests = Hyper G. Read diffs and approve without a browser. Steps in docs/raycast.md"
  hand "Raycast aliases: Open Project = op, Kill Port = kp"
  hand "optional: a task on Hyper Q, an issue on Hyper U, quicklinks and snippets. Steps in docs/raycast.md"
}
