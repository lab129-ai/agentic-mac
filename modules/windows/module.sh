# shellcheck shell=bash
# AeroSpace with named workspaces, for the apps you have.

pitch() { say "Every app gets its place. Hyper B is the browser, Hyper T the terminal, no more hunting for windows."; }
try_it() { say "Hyper B, then Hyper Tab. You jumped there and back."; }

steps() {
  local target="$HOME/.aerospace.toml" config existing=""
  package cask nikitabobko/tap/aerospace AeroSpace
  if [ -s "$HOME/.config/aerospace/aerospace.toml" ] && [ ! -e "$target" ]; then
    target="$HOME/.config/aerospace/aerospace.toml"
  fi
  if { [ -s "$target" ] || [ -L "$target" ]; } && ! recorded file "$target" >/dev/null; then existing=1; fi

  config=$(mktemp)
  {
    cat "$REPO/modules/windows/aerospace.toml"
    app_rules
  } >"$config"
  if [ -n "$existing" ] && [ -z "$REPLACE" ] && ! cmp -s "$config" "$target"; then
    case "$MODE" in
      plan)
        todo "REPLACE your $(short "$target"), only if you add --replace"
        say "        Two window configs cannot be merged. A copy is kept and undo puts yours back."
        ;;
      check) missing "$(short "$target") is your own, not ours" ;;
      apply) rm "$config" && stop "you already have $(short "$target"). Add --replace to use ours; a copy of yours is kept." ;;
    esac
  else
    [ -z "$existing" ] || [ "$MODE" != plan ] || todo "REPLACE your $(short "$target"), a copy is kept"
    own_file "$config" "$target"
  fi
  if [ "$MODE" = plan ]; then
    say "        Where your apps will open:"
    found_apps | awk -F'\t' '{ print "          Hyper " $1 "  " $2 }'
  fi
  rm -f "$config"
}

found_apps() { # workspace, name, bundle id
  local place name path id
  while IFS='|' read -r place name; do
    case "$place" in "#"* | "") continue ;; esac
    place=${place% }
    name=${name# }
    path=$(app_path "$name") || continue
    id=$(plutil -extract CFBundleIdentifier raw "$path/Contents/Info.plist" 2>/dev/null) || continue
    printf '%s\t%s\t%s\n' "$place" "$name" "$id"
  done <"$REPO/modules/windows/apps.txt"
}

app_rules() {
  local place name id
  while IFS=$'\t' read -r place name id; do
    [ -n "$id" ] || continue
    printf "[[on-window-detected]] # %s\nif.app-id = '%s'\nrun = 'move-node-to-workspace %s'\n" "$name" "$id" "$place"
  done <<EOF
$(found_apps)
EOF
}

by_hand() {
  hand "open AeroSpace and allow it under System Settings, Privacy & Security, Accessibility"
  hand "test: Hyper B, then Hyper Tab"
}
