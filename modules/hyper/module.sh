# shellcheck shell=bash
# Caps Lock becomes Hyper. The rule is added to your Karabiner config, nothing else changes.

pitch() { say "Caps Lock becomes Hyper: one hand, one letter, and you are anywhere on your Mac."; }
try_it() { say "hold Caps Lock and press a letter. Nothing is typed."; }

steps() {
  local file="$HOME/.config/karabiner/karabiner.json" state
  package cask karabiner-elements "Karabiner-Elements" password
  if [ "$MODE" = plan ] && ! command -v jq >/dev/null; then
    todo "add one rule to $(short "$file"): Caps Lock is Hyper"
    return 0
  fi
  command -v jq >/dev/null || stop "jq is missing. Run ./setup.sh apply base first."

  state=$(hyper_state "$file")
  case "$state" in
    ours) ok "Caps Lock is Hyper in $(short "$file")" ;;
    same) ok "your own Karabiner rule already makes Caps Lock Hyper" ;;
    taken)
      if [ "$MODE" = check ]; then missing "Caps Lock does something else in Karabiner"; else
        hand "Karabiner already uses Caps Lock for something else. I leave that alone."
        say "        Remove your Caps Lock setting in Karabiner-Elements, then run this module again."
      fi
      ;;
    broken) stop "$(short "$file") is not valid JSON. Please repair it first." ;;
    free)
      case "$MODE" in
        plan) todo "add one rule to $(short "$file"): Caps Lock is Hyper" ;;
        check) missing "Caps Lock is not Hyper yet" ;;
        apply) add_hyper_rule "$file" ;;
      esac
      ;;
  esac
}

# What does Caps Lock do in the selected profile? free, ours, same, taken or broken.
hyper_state() {
  if [ ! -s "$1" ]; then
    echo free
    return 0
  fi
  jq -r --arg d "$HYPER_RULE" '
    def caps: .from.key_code? == "caps_lock";
    def hyper: [.to[]? | .key_code, .modifiers[]?] | map(select(. != null) | sub("^(left|right)_"; "")) | unique
      == ["command", "control", "option", "shift"];
    ((.profiles | map(select(.selected))) + .profiles)[0] as $p
    | [$p.complex_modifications.rules[]? | select(.enabled != false)] as $rules
    | if any($rules[]; .description == $d) then "ours"
      elif any($rules[].manipulators[]?; caps and hyper) then "same"
      elif any($rules[].manipulators[]?, $p.simple_modifications[]?; caps) then "taken"
      else "free" end' "$1" 2>/dev/null || echo broken
}

add_hyper_rule() {
  local file=$1 new created=""
  mkdir -p "$(dirname "$file")"
  keep_copy "$file"
  if [ ! -s "$file" ]; then
    created=created
    echo '{"profiles": [{"name": "Default profile", "selected": true}]}' >"$file"
  fi
  new=$(mktemp)
  jq --indent 4 --arg d "$HYPER_RULE" --slurpfile rule "$REPO/modules/hyper/rule.json" '
    ((.profiles | map(.selected == true) | index(true)) // 0) as $i
    | .profiles[$i].complex_modifications.rules += [{description: $d} + $rule[0]]' "$file" >"$new"
  cat "$new" >"$file"
  rm "$new"
  # If the file is ours alone, undo may delete it, as long as nobody changed it
  record karabiner "$file" "${created:+$(sha "$file")}"
  todo "added the Caps Lock rule to $(short "$file")"
}

by_hand() {
  hand "open Karabiner-Elements and allow what it asks for: the driver extension, Input Monitoring and the background service"
  hand "if it asks for the keyboard type: ISO if there is a key between the left Shift and the next letter, ANSI if not"
  hand "test: hold Caps Lock and press a letter. Nothing must be typed"
}
