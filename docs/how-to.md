# How to work with several agents and one keyboard

This guide explains the setup and how to use it. You can follow it with or without an agent. The keys come from [keymap.md](keymap.md), which is always right if the two differ. There is also a [cheat sheet](cheat-sheet.html) to print.

**Contents**

1. [The idea](#1-the-idea)
2. [Set it up by hand](#2-set-it-up-by-hand)
3. [The Hyper key](#3-the-hyper-key)
4. [Windows and workspaces](#4-windows-and-workspaces)
5. [Raycast](#5-raycast)
6. [Terminal and shell](#6-terminal-and-shell)
7. [Agents in herdr](#7-agents-in-herdr)
8. [A project with two agents](#8-a-project-with-two-agents)
9. [When something does not work](#9-when-something-does-not-work)

---

## 1. The idea

The setup does two things, and both matter equally.

**You run several agents at once.** Each one has its own terminal and, if it changes code, its own copy of the project. You can see which agent is working and which one needs you.

**You do it from the keyboard.** Here is how you answer an agent that is waiting while you read something in the browser:

1. `Hyper A` takes you to the agent.
2. You read the question, choose with `↑` `↓` and press `Enter`.
3. `Hyper Tab` takes you back to the browser.

Four rules explain almost every key:

| Keys | Meaning |
|---|---|
| `Hyper` | Caps Lock, held down |
| `Hyper` + letter | Go to a place. The letter is the first letter of its name |
| `Hyper W`, then a letter | Send the current window to that place |
| `Ctrl B`, then a key | Do something in herdr, where your agents run |

### The first week

You do not need all the keys at once.

- **Day 1:** `Hyper T`, `Hyper B` and `Hyper Tab`. Terminal, browser, back.
- **Day 2:** `Hyper C` and `Hyper O`. Editor, open a project.
- **Day 3:** one agent in herdr, and `Hyper A` when it needs you.
- **After that:** a second agent in its own worktree, as in [chapter 8](#8-a-project-with-two-agents).

The eight [exercises](../exercises/) follow the same order.

---

## 2. Set it up by hand

If your agent does the setup, skip to the next chapter.

```sh
curl -L https://github.com/lab129-ai/agentic-mac/archive/refs/heads/main.tar.gz | tar xz
cd agentic-mac-main
./setup.sh plan            # shows every change, does nothing
./setup.sh apply base      # one module at a time
./setup.sh check           # tells you what is missing
```

Apply the modules in this order: `base`, `hyper`, `windows`, `launcher`, `terminal`, `agents`, `cockpit`. You can leave out any you do not want and run a module again at any time.

`./setup.sh undo` restores the files the setup changed. Installed apps stay on your Mac, and you get a list of them.

Some steps need your hands, because macOS asks for your permission:

| Module | What you do |
|---|---|
| `base` | Install Homebrew from [brew.sh](https://brew.sh), it asks for your password. Then tell Git your name and email |
| `hyper` | Enter your password for Karabiner-Elements. Open Karabiner-Elements and follow its instructions: allow the background services, Accessibility and the driver extension |
| `windows` | Allow Accessibility for AeroSpace |
| `launcher` | Set three hotkeys and two aliases, see [chapter 5](#5-raycast) |
| `agents` | Log in to your agents |

You find these permissions in System Settings under **Privacy & Security** and under **General → Login Items & Extensions**.

On a Mac that your employer manages, ask first. Some of these permissions may be blocked.

---

## 3. The Hyper key

Karabiner-Elements turns Caps Lock into Hyper. When you hold it, your Mac sees Command, Option, Shift and Control pressed together. Hardly any app uses that combination, so it does not get in the way of shortcuts you already know.

- Hold `Hyper` with your left little finger and tap the letter.
- Caps Lock no longer locks capitals. Hold `Shift` for them.
- Option on its own is never assigned. On a German keyboard it types `@`, `[`, `]`, `{`, `}`, `|` and `~`.

**Your own shortcuts.** These keys are free: `E`, `M`, `R`, `X` and `4` to `9`. `G`, `Q` and `U` are for Raycast, see [Raycast for your day](raycast.md). Exercise 7 puts one on `Hyper E`.

---

## 4. Windows and workspaces

AeroSpace arranges windows next to each other, so they do not overlap, and sorts them into workspaces. Each workspace has a key.

| Key | Workspace |
|---|---|
| `Hyper T` | Terminal |
| `Hyper C` | Code |
| `Hyper B` | Browser |
| `Hyper I` | AI apps |
| `Hyper S` | Social: Slack, Teams, Discord |
| `Hyper P` | Planning |
| `Hyper N` | Notes |
| `Hyper 1` `2` `3` | Whatever you put there |

New windows open on the workspace of their app. Apps you do not have are left out.

### Every day

| Key | What it does |
|---|---|
| `Hyper Tab` | Back to the previous workspace |
| `Hyper H` `J` `K` `L` | Focus the window left, down, up, right |
| `Hyper ←` `↓` `↑` `→` | Move the window |
| `Hyper F` | Fullscreen on and off |

### Change the layout

Press `Hyper W`, let go, then press one key.

| Key | What it does |
|---|---|
| A workspace letter or number | Send the window there and follow it |
| `←` `↓` `↑` `→` | Resize. Press as often as you like, then `Esc` |
| `H` `J` `K` `L` | Join with the neighbour on that side |
| `Space` | Side by side, or stacked |
| `E` | Make all windows equal |
| `F` | Let this window float, or tile it again |
| `R` | Reset the layout of this workspace |
| `M` | Move the workspace to the next monitor |
| `Esc` | Leave window mode |

**Example.** You want the documentation next to your editor. Go to the browser with `Hyper B`, press `Hyper W`, then `C`. The browser window is now next to your code. `Hyper W`, then `B` sends it back.

---

## 5. Raycast

`Cmd Space` opens Raycast. It starts everything that has no key of its own.

Raycast has no settings file, so you do this once by hand:

1. **Give Raycast `Cmd Space`.** In System Settings, open **Keyboard → Keyboard Shortcuts → Spotlight** and turn off the shortcut for the Spotlight search. Then set `Cmd Space` as the hotkey in the Raycast settings.
2. **Add the scripts.** In the Raycast settings, open **Script Commands → Add Script Directory** and choose the folder that the setup shows you.
3. **Record the hotkeys.** Find the command in the settings, click its hotkey field and press the keys.
4. **Pull requests on `Hyper G`.** Install the GitHub extension and sign in yourself, see [Raycast for your day](raycast.md). Then you read diffs and approve without a browser.
5. **Set two aliases** in the alias field of the two scripts.

| Command | Hotkey | Alias |
|---|---|---|
| Open Project | `Hyper O` | `op` |
| Kill Port | | `kp` |
| My Pull Requests (GitHub extension) | `Hyper G` | |
| Clipboard History | `Hyper V` | |
| Search Menu Items | `Hyper Space` | |

**Your own tools.** Tasks on `Hyper Q`, issues on `Hyper U`, links, snippets and more: [Raycast for your day](raycast.md).

If you cannot find a setting, type its name into the search field of the Raycast settings.

**Examples**

- Open a project: `Hyper O`, type `corner`, `Enter`. The project `corner-shop` opens in herdr.
- Free a port: `Cmd Space`, `kp`, `3000`, `Enter`. This ends the program that is using port 3000, so check that you no longer need it.

---

## 6. Terminal and shell

Ghostty is the terminal. `Hyper T` takes you there, and `Hyper Enter` opens a new window with herdr.

The setup adds one marked line to your `~/.zshrc`, which loads our settings. Your own stay as they are. These tools are worth learning first:

| Command | What it does |
|---|---|
| `z corner` | Jump to a folder you have been in before (zoxide) |
| `rg "price"` | Search the text of all files (ripgrep) |
| `fd cart` | Find files by name |
| `lg` | lazygit: Git in a clear view, also behind `Ctrl B`, `D` |
| `y` | yazi: browse files. When you quit, you are in that folder |
| `btop` | See what is using your Mac |
| `glow` | Read a Markdown file, nicely formatted |

---

## 7. Agents in herdr

herdr runs your agents inside the terminal. It has workspaces, tabs and panes, like tmux, and it knows what an agent is doing.

| State | Meaning |
|---|---|
| working | The agent is busy |
| blocked | It needs an answer or a permission from you |
| done | It has finished, and you have not looked yet |
| idle | It is ready for the next task |

herdr has its own workspaces, usually one per project. They all live in the Terminal workspace of AeroSpace.

All herdr keys work the same way: press `Ctrl B`, let go, then press the key.

| Key | What it does |
|---|---|
| `C` | New tab |
| `V` or `-` | Split the pane: side by side, or one above the other |
| `H` `J` `K` `L` | Focus another pane |
| `1` to `9` | Go to that tab |
| `G` | Search all agents and terminals |
| `A` or `Shift A` | Next or previous agent |
| `Shift G` | New worktree, from the main project |
| `M` | Back to the main project |
| `D` | See the changes in lazygit |
| `Z` | Zoom the pane, and back |
| `X` | Close the pane |
| `Shift C` | Remove this worktree |
| `Q` | Leave herdr. The agents keep running |
| `?` | Show all keys |

Some agents use `Ctrl B` themselves, for example Claude Code. Press `Ctrl B` twice to send it to the agent.

### Start an agent and answer it

Type `claude`, `codex` or `agy` in a pane and press `Enter`. Then give it a task.

When an agent needs you, `Hyper A` takes you there from any app. Agents that ask come first, then those that are done. Press it again for the next one. If nobody needs you, it takes you to the terminal.

Choose with `↑` `↓`, accept with `Enter`, refuse or stop with `Esc`. Read the question before you press `Enter`. An agent that asks whether it may delete something will do it if you say yes.

### All agents on one screen

`Hyper D` opens the dashboard. The agent that needs you is at the top, its terminal is on the right.

| Key | What it does |
|---|---|
| `↑` `↓` | Choose an agent |
| `Enter` | Go there |
| `N` | New agent in the same project |
| `P` | Send a prompt |
| `D` | Everything the branch changes, and back |
| `Y` | Accept the highlighted answer, after you read the question on the right |
| `Q` | Close the dashboard |

### Let agents use herdr

herdr has a command line, so your agents can use it too. You ask in plain words, and the agent runs the commands. The setup gives each agent a short guide for this, with rules: it keeps your focus where it is, closes only what it opened, and never answers another agent's questions. That stays with you.

**Read a document next to the conversation.** Ask your agent:

```
Open docs/login-plan.md in a pane to the right with glow, and keep the focus here.
```

The formatted file appears on the right. Read it and tell the agent on the left what to change; ask it to show the file again when it has saved it. `Ctrl B`, `L` takes you into the right pane to scroll, `Ctrl B`, `H` brings you back, and `Ctrl B`, `X` in the right pane closes it.

**Read it in an app instead.** For long texts a window can be easier on the eyes:

```
Open docs/login-plan.md in an app on workspace 3.
```

`Hyper 3` takes you there, `Hyper Tab` back. Any app that opens Markdown files works; name one if you like ("in One Markdown"). Workspaces `1` to `3` are free for this.

**Let one agent start another.** Ask for a reviewer, for example:

```
Start a second agent in a new tab, named reviewer, and ask it to review the changes on this branch. Tell me what it says.
```

The new tab is a normal terminal. `Ctrl B`, `G`, type `reviewer`, `Enter` takes you there, and you can read along or type into it yourself. If the reviewer asks for a permission, you answer it. The two agents do not share what they know, so the reviewer looks at the work without the first one's assumptions.

An agent that controls herdr can also type into other panes. Check what it wants to do before you allow it, as with any other command. Exercise 8 tries all three.

---

## 8. A project with two agents

The example is a made-up web shop, `corner-shop`. `./exercises/new-demo.sh` creates it for you. One agent builds the login form, the other repairs the search.

If both worked in the same folder, they would overwrite each other's changes. So each gets a Git worktree: a second checkout of the project, in its own folder and on its own branch.

### Open the project and start both agents

1. `Hyper O`, type `corner`, `Enter`.
2. Start the first agent:

   ```sh
   cr new login-form "Build the login form described in docs/login.md. Add tests. Commit when they pass."
   ```

   This creates the branch and the folder, starts the agent and gives it the task.
3. Start the second one, this time Codex:

   ```sh
   cr new -x fix-search "The search finds nothing if the word contains an umlaut. Write a test that shows it, then fix it. Commit when the tests pass."
   ```

4. `Hyper D` shows both at work.

`-c` starts Claude Code, `-x` Codex, `-a` Antigravity. Without one of them you get the first that is installed.

Three things are easy to miss:

- **New branches start from what the main project has checked out.** Keep it on `main`.
- **Worktrees separate files, not ports.** `cr new` therefore gives each one ten ports of its own and tells the agent. The first one is in `$PORT`.
- **A new worktree contains only what is in Git.** Files such as `.env` and installed packages are missing. Ask the agent to install the packages. Copy `.env` yourself, and only if the agent may use what is in it.

### The same without cr

1. `Ctrl B`, `Shift G`, type `login-form`, `Enter`. herdr creates the branch and the folder and opens them.
2. Type `claude`, `Enter`, then the task. Name a port if it starts a server.
3. `Ctrl B`, `M` takes you back to the main project. Inside a worktree, herdr refuses to create another one.
4. `Ctrl B`, `Shift G` for the next one.

### Do something else

`Hyper B` takes you to the browser, `Hyper C` to your editor. When an agent needs you, press `Hyper A`.

### Review the result

Look at one branch at a time.

1. Go to the `login-form` worktree with `Hyper A`, or search for it with `Ctrl B`, `G`, `/`.
2. `Ctrl B`, `D` opens lazygit. It shows what has not been committed yet. `Space` stages a file, `C` commits, `Q` closes lazygit. The very first time it greets you, press `Enter`.
3. See everything the branch changes compared to `main`:

   ```sh
   git diff main...login-form
   ```

4. If something is wrong, tell the agent. It still knows the task.

Read the tests as well. An agent can make a test pass by weakening it.

### Merge one after the other

1. Go back to the main project with `Ctrl B`, `M`, and check that you are on `main`.
2. Merge the first branch and run your tests:

   ```sh
   git merge login-form
   python3 -m unittest
   ```

3. Only then merge the second branch and run the tests again:

   ```sh
   git merge fix-search
   python3 -m unittest
   ```

Two branches can each be fine and still break something together. If you test after each merge, you know which one it was.

If your team works with pull requests, push the branches and open one for each instead.

### Clean up

```sh
cr clean
```

It goes through the worktrees of this project and asks about each one that is done. It keeps every worktree with changes that are not committed or not merged, and tells you why.

For a single worktree, also one you want to give up: go there and press `Ctrl B`, `Shift C`. The branch stays. **Careful:** if there are changes you did not commit, herdr refuses and asks again. A second `Enter` deletes them for good. Press `Esc` and commit first.

### How many agents?

Start with two. The limit is usually how much you can review with care, and changes nobody has read pile up quickly.

---

## 9. When something does not work

Run `./setup.sh check` first. It tells you which part is missing.

| Problem | What to try |
|---|---|
| Caps Lock still locks capitals | Open Karabiner-Elements. It shows which permission is missing |
| Hyper works, but windows do not react | Check that AeroSpace is running and has the Accessibility permission |
| `Hyper O`, `Hyper V` or `Hyper Space` does nothing | Record the hotkey in Raycast, see [chapter 5](#5-raycast) |
| A new app opens on the wrong workspace | Send it with `Hyper W` and the letter, then add the app to the AeroSpace config |
| The windows are in a mess | `Hyper W`, then `R` |
| `Hyper A` only takes you to the terminal | No agent needs you right now. `Ctrl B`, `G` shows all of them |
| herdr refuses to create a worktree | You are inside a worktree. `Ctrl B`, `M` takes you to the main project, see [chapter 8](#8-a-project-with-two-agents) |
| `Ctrl B` does nothing | You are in a terminal without herdr. `Hyper Enter` opens one with herdr |
| You want your old setup back | `./setup.sh undo` |
