# shellcheck shell=bash
# Ghostty, zsh and a prompt.

pitch() { say "A fast terminal with a prompt that shows branch and state, and suggestions while you type."; }
try_it() { say "open a new terminal window and type cd into a Git folder."; }

steps() {
  package cask ghostty Ghostty
  package cask font-jetbrains-mono-nerd-font
  package formula starship
  package formula zsh-autosuggestions
  package formula zsh-syntax-highlighting
  only_if_free "$REPO/modules/terminal/ghostty" "$HOME/.config/ghostty/config" "All keys work with it."
  only_if_free "$REPO/modules/terminal/starship.toml" "$HOME/.config/starship.toml" ""
  own_file "$REPO/modules/terminal/shell.zsh" "$OURS/shell.zsh"
  # shellcheck disable=SC2016 # the text goes into .zshrc as it is
  block "${ZDOTDIR:-$HOME}/.zshrc" '[ -r "$HOME/.config/agentic-mac/shell.zsh" ] && source "$HOME/.config/agentic-mac/shell.zsh"'
}

by_hand() { hand "open a new terminal window, so the shell settings are loaded"; }
