# shellcheck shell=bash
# herdr, its keys, and the scripts behind Hyper+A, Hyper+Enter, Ctrl+B M and Open Project.

pitch() { say "herdr runs your agents side by side and tells you which one needs you. Hyper A takes you there."; }
try_it() { say "Hyper Enter opens herdr. Start your agent there."; }

steps() {
  local config="$HOME/.config/herdr/config.toml" ours name
  package formula herdr
  for name in next-agent main-project open-herdr show-herdr open-project show-window; do
    own_file "$REPO/modules/agents/bin/$name" "$OURS/bin/$name" executable
  done

  if { [ -s "$config" ] || [ -L "$config" ]; } && ! recorded file "$config" >/dev/null; then
    # Your own config: add our keys, but only if there is no [keys] part they could collide with.
    if without_block "$config" | grep -Eq '^[[:space:]]*\[+keys'; then
      if [ "$MODE" = check ]; then
        ok "$(short "$config") has its own keys, so it stays as it is"
      else
        hand "your $(short "$config") has its own [keys]. I leave it alone. Add what you like from:"
        sed 's/^/        /' "$REPO/modules/agents/herdr-keys.toml"
      fi
    else
      block "$config" "$(cat "$REPO/modules/agents/herdr-keys.toml")"
    fi
  else
    ours=$(mktemp)
    cat "$REPO/modules/agents/herdr.toml" "$REPO/modules/agents/herdr-keys.toml" >"$ours"
    own_file "$ours" "$config"
    rm "$ours"
  fi

  # The same guide for every agent, so they can work next to you in herdr
  for name in "$HOME/.claude/skills" "$HOME/.agents/skills"; do
    own_file "$REPO/modules/agents/skill/herdr-at-work/SKILL.md" "$name/herdr-at-work/SKILL.md"
  done

  # herdr's own hooks: they tell herdr what an agent is doing, and let it restore sessions
  for name in claude codex agy; do
    if command -v "$name" >/dev/null || [ "$MODE" = plan ]; then integration "$name"; fi
  done
}

# integration AGENT: herdr integration install, only where nothing is there yet
integration() {
  local target=$1 state
  [ "$1" != agy ] || target=antigravity-cli
  if ! command -v herdr >/dev/null; then
    [ "$MODE" != plan ] || todo "herdr integration for $1, if you have it"
    return 0
  fi
  state=$(herdr integration status 2>/dev/null | sed -n "s/^$target: \([a-z ]*\).*/\1/p")
  state=${state% } # the line is "codex: not installed (path)"
  case "$state" in
    installed) ok "herdr knows $1" ;;
    "not installed")
      case "$MODE" in
        plan) todo "herdr integration install $target (if you have $1)" ;;
        check) missing "herdr integration for $1 is not installed" ;;
        apply)
          herdr integration install "$target" >/dev/null || stop "herdr integration install $target failed"
          record integration "$target"
          todo "herdr integration install $target"
          ;;
      esac
      ;;
    *) ok "herdr integration for $1: ${state:-unknown}. I leave it as it is" ;; # outdated: yours, update it with herdr
  esac
}

by_hand() {
  hand "log in to each agent once: start claude, codex or agy and follow what it says"
  hand "if herdr is running already: Ctrl B, then Shift R, loads the new keys"
  hand "allow notifications from herdr when macOS asks"
  hand "test: ask your agent \"Show me README.md in a pane beside you\""
}
