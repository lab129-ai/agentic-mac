# shellcheck shell=bash
# The steps a module is made of. Each one knows three modes: plan says what it would do,
# apply does it, check looks whether it is done. So the plan cannot differ from the result.

say() { printf '%s\n' "$*"; }
stop() { printf 'setup: %s\n' "$*" >&2; exit 1; }
heading() { printf '\n== %s\n' "$1"; }
# shellcheck disable=SC2088 # for people, not for the shell
short() { case "$1" in "$HOME"/*) printf '~/%s' "${1#"$HOME"/}" ;; *) printf '%s' "$1" ;; esac; }
sha() { shasum -a 256 <"$1" | cut -d' ' -f1; }
ok() { printf '  ok  %s\n' "$*"; }
todo() { printf '  +   %s\n' "$*"; }
hand() { printf '  ->  by hand: %s\n' "$*"; }
missing() {
  printf '  !!  %s\n' "$*"
  PROBLEMS=$((PROBLEMS + 1))
}

managed_mac() { profiles status -type enrollment 2>/dev/null | grep -q 'MDM enrollment: Yes'; }

load_settings() {
  if [ -z "$PROJECTS" ] && [ -r "$OURS/projects" ]; then PROJECTS=$(cat "$OURS/projects"); fi
  [ -n "$PROJECTS" ] || PROJECTS="$HOME/Projects"
  case "$PROJECTS" in
    "~"/*) PROJECTS="$HOME/${PROJECTS#"~/"}" ;; # an agent may pass a quoted ~
    /*) ;;
    *) PROJECTS="$PWD/$PROJECTS" ;;
  esac
}

# --- the list of changes ------------------------------------------------------------------------
# $STATE/changes has one line per change: module, kind, target, extra. Undo reads it.

record() { # kind, target, extra
  mkdir -p "$STATE"
  forget "$1" "$2"
  printf '%s\t%s\t%s\t%s\n' "$MODULE" "$1" "$2" "${3:-}" >>"$STATE/changes"
}
recorded() { # kind, target: prints extra
  [ -f "$STATE/changes" ] || return 1
  awk -F'\t' -v k="$1" -v t="$2" '$2 == k && $3 == t { print $4; found = 1 } END { exit !found }' "$STATE/changes"
}
forget() { # kind, target
  [ -f "$STATE/changes" ] || return 0
  awk -F'\t' -v k="$1" -v t="$2" '!($2 == k && $3 == t)' "$STATE/changes" >"$STATE/changes.new"
  mv "$STATE/changes.new" "$STATE/changes"
}

# Keep the file as it was before we touched it the first time. A link stays a link.
keep_copy() { # file
  [ -e "$1" ] || [ -L "$1" ] || return 0
  local copy="$STATE/backup$1"
  [ -e "$copy" ] || [ -L "$copy" ] || {
    mkdir -p "$(dirname "$copy")"
    cp -pR "$1" "$copy"
  }
}

# --- steps --------------------------------------------------------------------------------------

find_brew() {
  if command -v brew >/dev/null; then return 0; fi
  local dir
  for dir in /opt/homebrew/bin /usr/local/bin; do
    if [ -x "$dir/brew" ]; then
      PATH="$dir:$PATH"
      return 0
    fi
  done
  return 1
}

# package formula NAME | package cask NAME "App name" [password]
package() {
  local kind=$1 name=$2 app=${3:-} password=${4:-}
  if find_brew && brew list "--$kind" "${name##*/}" >/dev/null 2>&1; then
    ok "$name is installed"
    return 0
  fi
  if [ -n "$app" ] && app_path "$app" >/dev/null; then
    ok "$app is installed (not with Homebrew)"
    return 0
  fi
  case "$MODE" in
    plan) todo "install $name${password:+ (asks for your password)}" ;;
    check) missing "$name is not installed" ;;
    apply)
      find_brew || stop "Homebrew is missing. Run ./setup.sh apply base first."
      if [ -n "$password" ] && ! [ -t 0 ]; then
        hand "this one asks for your Mac password. Open a second Terminal window (Cmd N), paste this, then run this module again:"
        say "        brew install --$kind $name"
        exit 3
      fi
      todo "installing $name"
      brew install "--$kind" "$name" </dev/null >"${TMPDIR:-/tmp}/agentic-mac-brew.log" 2>&1 || {
        tail -n 15 "${TMPDIR:-/tmp}/agentic-mac-brew.log" >&2
        stop "could not install $name"
      }
      record package "$name" "$kind"
      ;;
  esac
}

# Folders where apps live. Tests point this somewhere else.
app_path() { # "App name": prints the path
  local dir
  while IFS= read -r dir; do
    if [ -d "$dir/$1.app" ]; then
      printf '%s\n' "$dir/$1.app"
      return 0
    fi
  done <<EOF
${AGENTIC_MAC_APPS:-/Applications
$HOME/Applications
/System/Applications}
EOF
  return 1
}

# own_file SOURCE TARGET [executable]: a file that is only ours, in a place nobody else uses.
own_file() {
  local source=$1 target=$2 mode=644
  if [ -n "${3:-}" ]; then mode=755; fi
  if [ -f "$target" ] && cmp -s "$source" "$target"; then
    [ "$MODE" != check ] || ok "$(short "$target")"
    [ "$MODE" != plan ] || ok "$(short "$target") is up to date"
    return 0
  fi
  case "$MODE" in
    plan) if [ -f "$target" ]; then todo "update $(short "$target")"; else todo "create $(short "$target")"; fi ;;
    check) missing "$(short "$target") is missing or was changed" ;;
    apply) write_file "$source" "$target" "$mode" ;;
  esac
}

# Write our version. If you changed the file after we wrote it, your version is kept beside it.
write_file() { # source, target, mode
  local before
  mkdir -p "$(dirname "$2")"
  if before=$(recorded file "$2"); then
    if [ -f "$2" ] && [ "$(sha "$2")" != "$before" ]; then
      cp -p "$2" "$2.yours"
      say "      you had changed $(short "$2"). Your version is now $(short "$2").yours"
    fi
  else
    keep_copy "$2"
    if [ -L "$2" ]; then rm "$2"; fi # replace the link, not the file it points to
  fi
  install -m "$3" "$1" "$2"
  record file "$2" "$(sha "$2")"
  todo "wrote $(short "$2")"
}

# only_if_free SOURCE TARGET WHY: write a config, but leave an existing one alone.
only_if_free() {
  if { [ -s "$2" ] || [ -L "$2" ]; } && ! recorded file "$2" >/dev/null; then
    ok "you already have $(short "$2"), it stays as it is. $3"
    return 0
  fi
  own_file "$1" "$2"
}

BLOCK_START="# >>> agentic-mac >>>"
BLOCK_END="# <<< agentic-mac <<<"

without_block() { # file
  [ -f "$1" ] || return 0
  awk -v a="$BLOCK_START" -v b="$BLOCK_END" '$0 == a { skip = 1 } !skip { print } $0 == b { skip = 0 }' "$1"
}

# block TARGET TEXT: add a marked block at the end of a file that is yours.
block() {
  local target=$1 wanted new created=""
  wanted=$(printf '%s\n%s\n%s' "$BLOCK_START" "$2" "$BLOCK_END")
  if [ -f "$target" ] && awk -v a="$BLOCK_START" -v b="$BLOCK_END" '$0 == a { p = 1 } p { print } $0 == b { p = 0 }' "$target" |
    cmp -s - <(printf '%s\n' "$wanted"); then
    ok "our block is in $(short "$target")"
    return 0
  fi
  case "$MODE" in
    plan) todo "add a marked block to $(short "$target"), the rest stays:" && printf '%s\n' "$2" | sed 's/^/        /' ;;
    check) missing "our block is not in $(short "$target")" ;;
    apply)
      mkdir -p "$(dirname "$target")"
      keep_copy "$target"
      if [ ! -e "$target" ]; then created=created; else created=$(recorded block "$target" || true); fi
      new=$(mktemp)
      without_block "$target" >"$new"
      printf '%s\n' "$wanted" >>"$new"
      cat "$new" >"$target" # not mv: keeps a link and the permissions
      rm "$new"
      record block "$target" "$created"
      todo "added our block to $(short "$target")"
      ;;
  esac
}

# git_default KEY VALUE: only if you have not set it.
git_default() {
  local now
  now=$(git config --global --get "$1" 2>/dev/null || true)
  if [ -n "$now" ]; then
    ok "git $1 = $now"
    return 0
  fi
  case "$MODE" in
    plan) todo "set git $1 = $2" ;;
    check) missing "git $1 is not set" ;;
    apply)
      git config --global "$1" "$2"
      record git "$1" "$2"
      todo "set git $1 = $2"
      ;;
  esac
}
