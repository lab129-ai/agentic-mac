# For agents

You are here for one of two reasons: to set up somebody's Mac, or to change this repo.

## Set up a Mac

The person decides, you do the work. Use plain words. They may not know Homebrew or AeroSpace.

1. Run `./setup.sh plan`. Add `--projects FOLDER` if their projects are not in `~/Projects`; ask.
2. Tell them in a few sentences what would change. Name every line that says REPLACE, and everything marked "by hand". Wait for a yes.
3. Apply one module at a time, in this order: `base`, `hyper`, `windows`, `launcher`, `terminal`, `agents`, `cockpit`. After each one, show them the "by hand" lines and wait until they have done them.
4. After `launcher`, offer [docs/raycast.md](docs/raycast.md). If they use GitHub, recommend its first part, `Hyper G` for pull requests. Then ask once which of these they use: Todoist, Things, Linear, Jira, Slack, Spotify. Walk them only through the matching rows, one step at a time, and wait for "done" after each. No answer means skip it. Rules for this part:
   - They create accounts and sign in themselves. Never type passwords or tokens.
   - Suggest only the keys on that page. If they want a taken key, say what it already does.
   - Do not read or quote the clipboard history, and do not look at tasks, issues or messages. A test only checks that the window opens.
5. Run `./setup.sh check`. Say what works and what is still missing. Do not claim that a key works because a file is there: ask them to press it.
6. Offer the first exercise, `exercises/1-change-places.md`.

What to say at each module, for the person:

| Module | They do by hand | Test together |
|---|---|---|
| `base` | Install Homebrew in their own terminal if missing (password). Tell Git their name and email | `rg --version` |
| `hyper` | Karabiner: password, driver extension, Input Monitoring, background service; ISO or ANSI keyboard | Caps Lock + a letter types nothing |
| `windows` | Accessibility for AeroSpace | `Hyper B`, `Hyper Tab` |
| `launcher` | `Cmd Space` for Raycast, script folder, hotkeys, aliases. Then the optional Raycast part below | `Hyper O`, type a project name |
| `terminal` | Open a new terminal window | the prompt shows the branch in a Git folder |
| `agents` | Log in to each agent once: start `claude`, `codex` or `agy` in herdr and follow it. Allow herdr's notifications | `Hyper Enter`, then `Ctrl B`, `?` |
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
