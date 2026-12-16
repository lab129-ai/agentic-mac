# Keymap

This file is the source of truth. Configs, how-to, exercises and cheat sheet follow it.

The goal has two equal halves: run several agents at once, and do it without touching the mouse.

## Four ideas to remember

1. **Hyper is Caps Lock.** Hold it and press a letter. It works in every app.
2. **Hyper + letter takes you somewhere.** The letter is the first letter of the place.
3. **Hyper + W, then a letter, changes the window.** The same letter now *sends* the window there.
4. **Ctrl + B, then a letter, controls herdr**, the place where your agents run.

Ten keys cover most of the day:

| Key | What it does |
|---|---|
| `Hyper T` | **T**erminal, where your agents are |
| `Hyper A` | next **A**gent that needs you |
| `Hyper C` | **C**ode |
| `Hyper B` | **B**rowser |
| `Hyper Tab` | back to where you were |
| `Hyper O` | **O**pen a project |
| `Hyper H` / `Hyper L` | window to the left / right |
| `Ctrl B`, `Shift G` | new **g**it worktree for one more agent |
| `Ctrl B`, `D` | **d**iff: see what the agent changed |
| `Cmd Space` | Raycast, for everything else |

## Places: Hyper + letter

| Key | Workspace | Apps that open there, if you have them |
|---|---|---|
| `T` | Terminal | Ghostty with herdr |
| `C` | Code | Zed, VS Code, Cursor, JetBrains |
| `B` | Browser | Chrome, Safari, Firefox, Arc |
| `I` | A**I** apps | Claude, Codex, Antigravity |
| `S` | Social | Slack, Teams, Discord |
| `P` | Planning | Linear, Todoist |
| `N` | Notes | Obsidian, Notes, Notion |
| `1` `2` `3` | scratch | whatever you put there |

Apps you don't have are left out. The setup shows the list before it writes anything.

## Actions: Hyper + key

| Key | What it does | Set by |
|---|---|---|
| `A` | go to the next agent that needs you: first those that ask, then those that are done; press again for the next one | AeroSpace |
| `D` | **d**ashboard: all agents on one screen | AeroSpace |
| `Enter` | open a terminal window with herdr | AeroSpace |
| `Tab` | previous workspace | AeroSpace |
| `H` `J` `K` `L` | focus the window left, down, up, right | AeroSpace |
| `←` `↓` `↑` `→` | move the window | AeroSpace |
| `F` | fullscreen on and off | AeroSpace |
| `W` | window mode, see below | AeroSpace |
| `G` | **G**itHub: your pull requests; read the diff and approve without a browser | Raycast, by hand |
| `O` | open a project | Raycast, by hand |
| `V` | clipboard history (paste older things) | Raycast, by hand |
| `Space` | search the menus of the current app | Raycast, by hand |

"By hand": Raycast has no settings file, so you record these four hotkeys once. `G` needs the GitHub extension, see [raycast.md](raycast.md).

### Optional: your own tools

For tools you use every day ([raycast.md](raycast.md)). Raycast, by hand.

| Key | What it does |
|---|---|
| `Q` | **q**uick add a task to your to-do app |
| `U` | create an iss**u**e in Linear or Jira |

Two short names to type in Raycast (`Cmd Space`): `op` opens a project, `kp` frees a port, and, if you set them up, `lh` opens localhost with a port, `rr` your review requests. You set them by hand, too.

**Free for your own shortcuts:** `E` `M` `R` `X` and `4` to `9`. Exercise 7 uses `Hyper E`.

## Window mode: Hyper + W, then one key

| Key | What it does |
|---|---|
| `T` `C` `B` `I` `S` `P` `N` `1` `2` `3` | send the window there and follow it |
| `H` `J` `K` `L` | join with the neighbour on that side, for nested splits |
| `←` `↓` `↑` `→` | resize; stays in window mode, so press repeatedly |
| `Space` | side by side, or stacked on top of each other |
| `E` | make all windows **e**qual |
| `F` | **f**loat this window, or tile it again |
| `R` | **r**eset the layout of this workspace |
| `M` | move the workspace to the next **m**onitor |
| `Esc` | leave window mode |

## Agents: Ctrl + B, then one key

Press `Ctrl B`, let go, then press the key. These are herdr's own defaults, except the five marked "ours". `Ctrl B`, `?` shows them all. If the agent needs a `Ctrl B` itself, press it twice.

| Key | What it does |
|---|---|
| `Shift G` | new **g**it worktree: type a branch name, `Enter`. Works from the main project only |
| `M` | back to the **m**ain project (ours) |
| `C` | new tab (**c**reate) |
| `V` / `-` | split the pane: side by side / one above the other |
| `H` `J` `K` `L` | focus the pane left, down, up, right |
| `1` to `9` | go to that tab |
| `G` | **g**o to: search all agents and terminals |
| `A` / `Shift A` | next / previous **a**gent (ours) |
| `D` | **d**iff and commit in lazygit; `Q` closes it (ours). The very first time, `Enter` closes its greeting |
| `Z` | **z**oom the pane, and back |
| `X` | close the pane |
| `Shift C` | **c**lean up: remove this worktree, the branch stays (ours) |
| `Q` | **q**uit the view; the agents keep running |

**Careful with clean up:** if there are changes you did not commit, herdr refuses first and asks again. A second `Enter` then deletes them for good. Press `Esc` and commit instead.

To start an agent, type its name in the pane: `claude`, `codex` or `agy`.

Agents can open panes and tabs themselves, for example a document beside them or a reviewer in its own tab. You move with the same keys: `Ctrl B`, `L` and `H` between panes, `Ctrl B`, `G` to a tab by name, `Ctrl B`, `X` closes a pane.

### Answering an agent

| Key | What it does |
|---|---|
| `↑` `↓` | choose |
| `Enter` | accept the highlighted answer |
| `Esc` | cancel, or stop the agent |

Read before you press `Enter`. `Hyper A` brings you to the question, it never answers it.

## Cockpit: cr

`cr` starts an agent together with its worktree and its ports, and shows all agents on one screen. It uses the same worktrees as herdr, so all keys above work with them.

| Type | What it does |
|---|---|
| `cr new login-form "task"` | new worktree from the main project, ten ports of its own, agent, task. Works from a worktree, too. `-c`, `-x` or `-a` picks claude, codex or agy |
| `cr hq` | the dashboard, the same as `Hyper D` |
| `cr ls` | the dashboard as a list |
| `cr go login` | go to the agent whose name contains "login" |
| `cr clean` | remove worktrees whose work is merged. It asks for each one and keeps everything that is not committed or not merged |

**Which way to start an agent?** `cr new` is the recommended one: one line instead of five steps, and two agents never get the same port. `Ctrl B`, `Shift G` is for a worktree without an agent, or if you do not use the module `cockpit`.

Keys in the dashboard:

| Key | What it does |
|---|---|
| `↑` `↓` | choose an agent; its terminal is on the right |
| `Enter` | go there |
| `N` | **n**ew agent in the project of this row |
| `P` | send a **p**rompt |
| `D` | **d**iff: everything the branch changes, and back |
| `Y` | **y**es: accept the highlighted answer of the question on the right |
| `R` | **r**efresh now |
| `Q` | **q**uit |

`Y` only works if you can see the question. If the agent asks something else in the meantime, nothing is sent.

## One task without a mouse

1. `Hyper O`, type the project name, `Enter`: the project opens in herdr.
2. `cr new login-form "Build the login form in docs/login.md"`: the first agent.
3. `cr new -x fix-search "The search does not find umlauts"`: a second one, in its own copy.
4. `Hyper D`: both at work.
5. `Hyper B`: do something else.
6. `Hyper A`: an agent has a question. Read it, choose, `Enter`.
7. `Ctrl B`, `D`: read the diff, commit, `Q`.
8. `Ctrl B`, `M`, then `git merge login-form`.
9. `cr clean`, `Y`, `Enter`: the worktree and its branch are gone.

Without `cr`: `Ctrl B`, `Shift G`, type `login-form`, `Enter`, then `claude` and the task. `Ctrl B`, `M` goes back to the main project, where you start the next one. `Ctrl B`, `Shift C` removes a worktree.

New worktrees start from the branch that is checked out in the main project.

## The no-mouse rule

Every step of daily work must be possible with the keyboard alone. This is checked like a test:

| Step | Keys | Checked how |
|---|---|---|
| switch workspace | `Hyper` + letter | AeroSpace test |
| focus, move, resize, send a window | `Hyper` + `H J K L`, arrows, `W` | AeroSpace test |
| open a project | `Hyper O` | script test; the hotkey by hand |
| new worktree | `cr new`, or `Ctrl B`, `Shift G` | herdr test, keys only |
| start an agent | `cr new`, or type its name | run with each agent |
| switch between agents | `Hyper A`; `Hyper D`; `Ctrl B`, `A`; `Ctrl B`, `G`; `Ctrl B`, `M` | herdr test, keys only |
| approve or refuse | arrows, `Enter`, `Esc`; `Y` in the dashboard | run with each agent |
| review and commit | `Ctrl B`, `D` | herdr test, keys only |
| clean up | `cr clean`, or `Ctrl B`, `Shift C` | herdr test, keys only |

The one exception is the first setup: macOS wants you to click when you grant permissions.

## Rules for changing this map

- **Option alone is never bound.** On a German keyboard it types `@ [ ] { } | ~`.
- **With Hyper, only keys that sit in the same place on German and US keyboards:** letters except `Y` and `Z`, digits, arrows, `Enter`, `Tab`, `Space`. AeroSpace looks at the position of a key, not at what is printed on it.
- **Never `Hyper .`** macOS uses it to write a system diagnosis.
- **In herdr, any character is fine.** It sees what you type, not where the key is.
- **One letter, one meaning.** If a key needs an explanation, pick another one.
- **Caps Lock no longer locks.** Hold `Shift` for capitals.
