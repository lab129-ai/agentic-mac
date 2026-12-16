# Shell settings from agentic-mac, loaded by one line in your ~/.zshrc.
# It only adds what is not there yet.

if ! (( $+commands[brew] )); then
  for _brew in /opt/homebrew/bin/brew /usr/local/bin/brew; do
    [[ -x $_brew ]] && eval "$($_brew shellenv)" && break
  done
  unset _brew
fi
typeset -U path
path=("$HOME/.local/bin" $path "$HOME/.config/agentic-mac/bin") # ours last: your own commands win

# Completion
(( $+functions[compdef] )) || { autoload -Uz compinit && compinit }

# z jumps to folders, Ctrl+R searches the history, Ctrl+T picks a file
(( $+functions[z] )) || (( ! $+commands[zoxide] )) || eval "$(zoxide init zsh)"
if (( $+commands[fzf] )) && ! (( $+functions[fzf-history-widget] )); then
  (( $+commands[fd] )) && export FZF_CTRL_T_COMMAND="${FZF_CTRL_T_COMMAND:-fd --type f --hidden --exclude .git}"
  FZF_ALT_C_COMMAND= source <(fzf --zsh) # empty: fzf would bind Option+C, which types a character
fi

# The prompt, unless you have your own
if (( $+commands[starship] )) && [[ -z $STARSHIP_SHELL && -z $ZSH_THEME && -z $P9K_VERSION ]]; then
  eval "$(starship init zsh)"
fi

# Short names, unless you use them already
_short() { (( $+aliases[$1] || $+functions[$1] || $+commands[$1] )) || alias "$1=$2" }
_short lg lazygit
_short ll 'eza -la --git --group-directories-first'
unfunction _short

# y: browse files, and be in that folder when you quit
if ! (( $+functions[y] || $+aliases[y] )); then
  y() {
    local tmp cwd
    tmp=$(mktemp -t yazi-cwd)
    yazi "$@" --cwd-file="$tmp"
    cwd=$(<"$tmp")
    rm -f -- "$tmp"
    [[ -n $cwd && $cwd != $PWD ]] && cd -- "$cwd"
  }
fi

# Suggestions while you type, and colors. Colors must come last.
for _plugin in zsh-autosuggestions zsh-syntax-highlighting; do
  if [[ -r $HOMEBREW_PREFIX/share/$_plugin/$_plugin.zsh ]]; then
    case $_plugin in
      zsh-autosuggestions) (( $+functions[_zsh_autosuggest_start] )) && continue ;;
      zsh-syntax-highlighting) (( $+functions[_zsh_highlight] )) && continue ;;
    esac
    source "$HOMEBREW_PREFIX/share/$_plugin/$_plugin.zsh"
  fi
done
unset _plugin
