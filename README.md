# agentic-mac

A Mac setup for working with several coding agents at once, driven from the keyboard.

- **Several agents.** Each one has its own terminal and its own copy of the project. You see who is working and who needs you.
- **No mouse in daily work.** Hold Caps Lock and press a letter to go to a place. `Hyper A` takes you to the agent that needs you.

It works with Claude Code, Codex and Antigravity, on German and US keyboards.

## Let your agent set it up

Give your agent this repo and say:

> Read AGENTS.md and set up my Mac with it. Show me the plan first.

## Or do it yourself

```sh
curl -L https://github.com/lab129-ai/agentic-mac/archive/refs/heads/main.tar.gz | tar xz
cd agentic-mac-main
./setup.sh plan          # shows every change, changes nothing
./setup.sh apply base    # then hyper, windows, launcher, terminal, agents, cockpit
./setup.sh check
```

| Module | What you get |
|---|---|
| `base` | Homebrew packages: git, gh, ripgrep, fd, fzf, zoxide, lazygit, yazi and a few more |
| `hyper` | Caps Lock becomes Hyper, with [Karabiner-Elements](https://karabiner-elements.pqrs.org) |
| `windows` | named workspaces with [AeroSpace](https://github.com/nikitabobko/AeroSpace) |
| `launcher` | [Raycast](https://raycast.com) with Open Project and Kill Port |
| `terminal` | [Ghostty](https://ghostty.org), zsh suggestions, a prompt |
| `agents` | [herdr](https://herdr.dev) for several agents, worktrees and reviews |
| `cockpit` | `cr`: an agent with its own worktree and ports in one line, and all agents on one screen |

You can leave modules out. `agents` needs `terminal`, `cockpit` needs `agents`, and `Hyper` keys need `hyper` and `windows`.

## What happens to your files

- `plan` lists every file and program before anything changes.
- Your `.zshrc`, Karabiner and herdr configs stay. We add one marked part to each.
- Your Ghostty and Starship configs are left alone if you have them.
- Your AeroSpace config is replaced only if you say `--replace`. A copy is kept.
- `./setup.sh undo` puts everything back. If you changed one of our files, your version is kept beside it as `.yours`. Programs stay installed, and you get the commands to remove them.

Nothing is sent anywhere. Programs come from Homebrew, the library for the dashboard from PyPI, with fixed checksums.

## Learn it

- [How-to](docs/how-to.md): the whole setup, explained
- [Cheat sheet](docs/cheat-sheet.html): one page to print
- [Eight exercises](exercises/README.md): from the first key to agents that work beside you
- [Raycast for your day](docs/raycast.md): tasks, issues, reviews on Hyper keys
- [Keymap](docs/keymap.md): every key, and why

## What you need

macOS 15 or newer. On a Mac that your employer manages, ask first. Raycast from Homebrew needs an Apple chip.

## Test it

```sh
tests/run.sh     # needs uv; uses a throwaway home folder and a pretend Homebrew
```

MIT license.
