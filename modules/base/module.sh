# shellcheck shell=bash
# Homebrew, Git basics, command line tools.

pitch() { say "The tools every terminal day needs: fast search, Git in a clear view, folders you jump to by name."; }
try_it() { say "rg TODO searches all files, lg shows Git, z and a folder name jumps there."; }

steps() {
  local name
  if find_brew; then
    ok "Homebrew is installed"
  else
    case "$MODE" in
      plan) hand "install Homebrew (asks for your password)" ;;
      check) missing "Homebrew is not installed" ;;
      apply)
        hand "install Homebrew yourself, it asks for your Mac password. Either:"
        say "        - download the .pkg from https://github.com/Homebrew/brew/releases/latest and open it, or"
        say "        - open a second Terminal window (Cmd N) and paste the command from https://brew.sh"
        say "        It also installs Apple's developer tools. Then run ./setup.sh apply base again."
        exit 3
        ;;
    esac
  fi
  while read -r name _; do package formula "$name"; done <"$REPO/modules/base/packages.txt"
  if [ "$MODE" = plan ] && ! find_brew; then
    todo "set git init.defaultBranch and push.autoSetupRemote, if you have not set them"
  else
    git_default init.defaultBranch main
    git_default push.autoSetupRemote true
  fi
}

by_hand() {
  if find_brew && [ -z "$(git config --global --get user.email || true)" ]; then
    hand "tell Git who you are: git config --global user.name \"...\" and user.email \"...\""
  fi
}
