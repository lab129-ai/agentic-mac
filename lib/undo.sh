# shellcheck shell=bash
# Take our changes back, newest first. What you changed yourself since then is never lost.

undo() { # modules
  local lines module kind target extra packages="" found=""
  if [ ! -s "$STATE/changes" ]; then
    say "Nothing to undo."
    return 0
  fi
  lines=$(tail -r "$STATE/changes")
  while IFS=$'\t' read -r module kind target extra; do
    case " $1 " in *" $module "*) ;; *) continue ;; esac
    found=1
    case "$kind" in
      file) undo_file "$target" "$extra" ;;
      block) undo_block "$target" "$extra" ;;
      karabiner) undo_karabiner "$target" "$extra" ;;
      git) if [ "$(git config --global --get "$target" || true)" = "$extra" ]; then git config --global --unset "$target"; fi ;;
      integration) herdr integration uninstall "$target" >/dev/null 2>&1 && say "  herdr integration uninstall $target" || true ;;
      package) packages="$packages  brew uninstall --$extra $target"$'\n' ;;
    esac
    forget "$kind" "$target"
  done <<<"$lines"
  if [ -z "$found" ]; then
    say "Nothing to undo."
    return 0
  fi
  if [ -n "$packages" ]; then
    say ""
    say "These programs were installed and stay. To remove them:"
    printf '%s' "$packages"
  fi
  say ""
  say "Set by hand, so take it back by hand: Raycast hotkeys, Cmd+Space, macOS permissions, AeroSpace under Login Items."
  say "Copies of your files stay in $(short "$STATE/backup")."
}

put_back() { # target: true if there was a file before us
  local copy="$STATE/backup$1"
  [ -e "$copy" ] || [ -L "$copy" ] || return 1
  rm -f "$1"
  cp -pR "$copy" "$1"
  rm -f "$copy" # a later apply keeps a fresh copy
}

undo_file() { # target, checksum of what we wrote
  if [ -f "$1" ] && [ "$(sha "$1")" != "$2" ]; then
    cp -p "$1" "$1.yours"
    say "  you had changed $(short "$1"). Your version is now $(short "$1").yours"
  fi
  if put_back "$1"; then
    say "  put back $(short "$1")"
  else
    rm -f "$1"
    say "  removed $(short "$1")"
    rmdir -p "$(dirname "$1")" 2>/dev/null || true # only empty folders
  fi
}

undo_block() { # target, "created" if the file was not there before
  local new
  [ -f "$1" ] || return 0
  new=$(mktemp)
  without_block "$1" >"$new"
  if [ "$2" = created ] && [ ! -s "$new" ]; then
    rm "$1"
    say "  removed $(short "$1")"
  else
    cat "$new" >"$1"
    say "  took our block out of $(short "$1")"
  fi
  rm "$new"
  rm -f "$STATE/backup$1"
}

undo_karabiner() { # target, checksum if the file was not there before
  local new
  [ -f "$1" ] || return 0
  if [ "$(sha "$1")" = "$2" ]; then
    rm "$1"
    say "  removed $(short "$1")"
    return 0
  fi
  new=$(mktemp)
  jq --indent 4 --arg d "$HYPER_RULE" \
    '(.profiles[]?.complex_modifications.rules | arrays) |= map(select(.description != $d))' "$1" >"$new"
  cat "$new" >"$1"
  rm "$new" "$STATE/backup$1" 2>/dev/null || true
  say "  took the Caps Lock rule out of $(short "$1")"
}
