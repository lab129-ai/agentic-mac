# For agents

You are here for one of two reasons: to set up somebody's Mac, or to change this repo.

## Set up a Mac

The person decides, you do the work. Use plain words. They may not know Homebrew or AeroSpace, and their Mac may have nothing on it but you: no Homebrew, no developer tools, no Git. Build it up with them, one step at a time, and never assume that something is already there.

### When a step needs them

You run without a terminal of your own, so anything that asks for the Mac password is theirs. `setup.sh` stops with exit code 3 and prints the command. Then:

1. Tell them in one sentence why: "This needs your Mac password, so you type it yourself."
2. Tell them how: "Press `Cmd N` for a second Terminal window, paste this command, press `Enter`, type your password (you will not see it), press `Enter`."
3. Give them exactly one command. Wait until they say it is done, then run the same module again.

The usual ones on a new Mac:

| What | Their command, or what they click |
|---|---|
| Homebrew | Download the `.pkg` from https://github.com/Homebrew/brew/releases/latest and open it, or paste the command from https://brew.sh. It also installs Apple's developer tools; that takes a few minutes. |
| Apple's developer tools alone, if Git is missing and they skip Homebrew | `xcode-select --install`, then click Install |
| Karabiner-Elements | `brew install --cask karabiner-elements` |

After Homebrew, `setup.sh` finds it by itself. Their own Terminal finds it in a new window.

### Moving into herdr

You start in a plain Terminal. After `agents`, they move over: `Hyper Enter` opens Ghostty with herdr. Ask them to start you there again (`claude --continue`, `codex resume` or `agy`) and go on with `cockpit` and the exercises from inside herdr. Only then can you use the herdr commands below.

### Steps

1. Run `./setup.sh plan`. Add `--projects FOLDER` if their projects are not in `~/Projects`; ask.
2. Present the plan as what they will be able to do, not as a list of packages: each module starts with one line about that. Make them curious, keep it short, then say in a few sentences what would change. Name every line that says REPLACE, and everything marked "by hand". Wait for a yes.
3. Apply one module at a time, in this order: `base`, `hyper`, `windows`, `launcher`, `terminal`, `agents`, `cockpit`. After each one, show them the "by hand" lines and wait until they have done them. Then let them try the line after "Try it" right away, so every module ends with something that works.
4. After `launcher`, offer [docs/raycast.md](docs/raycast.md). If they use GitHub, recommend its first part, `Hyper G` for pull requests. Then ask once which of these they use: Todoist, Things, Linear, Jira, Slack, Spotify. Walk them only through the matching rows, one step at a time, and wait for "done" after each. No answer means skip it. Rules for this part:
   - They create accounts and sign in themselves. Never type passwords or tokens.
   - Suggest only the keys on that page. If they want a taken key, say what it already does.
   - Do not read or quote the clipboard history, and do not look at tasks, issues or messages. A test only checks that the window opens.
5. Run `./setup.sh check`. Say what works and what is still missing. Do not claim that a key works because a file is there: ask them to press it.
6. Offer the first exercise, `exercises/1-change-places.md`.

What to say at each module, for the person:

| Module | They do by hand | Test together |
|---|---|---|
| `base` | Install Homebrew if missing (see above). Tell Git their name and email | `rg --version` |
| `hyper` | Install Karabiner in their own window (password), then allow its driver extension, Input Monitoring, background service; ISO or ANSI keyboard | Caps Lock + a letter types nothing |
| `windows` | Accessibility for AeroSpace | `Hyper B`, `Hyper Tab` |
| `launcher` | `Cmd Space` for Raycast, script folder, hotkeys, aliases. Then the optional Raycast part below | `Hyper O`, type a project name |
| `terminal` | Open a new terminal window | the prompt shows the branch in a Git folder |
| `agents` | Move into herdr (see above). Log in to each other agent they want once: start it in herdr and follow it. Allow herdr's notifications | `Hyper Enter`, then `Ctrl B`, `?` |
| `cockpit` | nothing | open a project, `Hyper D` |

After `agents`, every agent has the guide `herdr-at-work` (in `~/.claude/skills` and `~/.agents/skills`), and herdr's own hooks for the agents that are installed. For herdr commands, run `herdr --skill`; the installed version is right if anything here differs. Offer exercise 8 to show what agents can do in herdr.

Rules:

- **Passwords are theirs.** Exit code 3 means a step needs the person, usually for the Mac password. Give them the command for their own terminal. Never ask for a password and never use `sudo`.
- **Managed Mac.** If the script says the Mac is managed by a company, ask whether they may change it. Use `--company-mac-ok` only after they say yes.
- **`--replace` only after a yes** to exactly that.
- **Do not edit their configs around the script.** If a step fails, show the message. `./setup.sh undo` puts things back.
- macOS permissions and Raycast hotkeys can only be set by hand. Walk them through it, one at a time.

## Change this repo

- `docs/keymap.md` is the source for all keys. Change it first, with its rules, then the configs, the how-to and the cheat sheet.
- `setup.sh` runs with bash 3.2, the one in macOS. Steps live in `lib/steps.sh`; `plan`, `apply` and `check` use the same ones, so a plan cannot differ from the result.
- Never try `apply` or `undo` on a real home folder. Run `tests/run.sh`, then try it in a virtual machine.
- Every change to a file needs a way back in `lib/undo.sh`, and a test.
- No personal data, no secrets, in files or in commits.
