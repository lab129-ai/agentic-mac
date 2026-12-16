# Raycast for your day

Optional. The setup gives you Raycast with `Cmd Space`, `Hyper O`, `Hyper V` and `Hyper Space`. This page adds the tools you use every day. Set up only what matches your tools; each part takes a minute or two.

Raycast has no settings file, so all of this is done by hand, once. An agent can walk you through it, but you sign in to each service yourself.

**Give a command a key or a short name.** Select the command in Raycast, press `Cmd K`, choose **Configure Command**, then **Set Hotkey** or **Set Alias**. For a Hyper key, hold Caps Lock and press the letter; Raycast shows it as `⌃⌥⇧⌘` and the letter. The other way: Raycast settings (`Cmd ,`), **Shortcuts**, find the command.

## 1. First: pull requests on Hyper G

With several agents you review many pull requests. `Hyper G` shows yours without a browser.

1. `Cmd Space`, type `Store`, `Enter`. Search **GitHub**, `Enter` installs it.
2. `Cmd Space`, type `My Pull Requests`. It asks you to sign in to GitHub in the browser. Do that yourself.
3. With **My Pull Requests** selected: `Cmd K`, **Configure Command**, **Set Hotkey**, `Hyper G`.

Reviewing a pull request:

| Step | Keys |
|---|---|
| Open the list | `Hyper G` |
| Choose a pull request | `↑` `↓` |
| Read the changes | `Cmd K`, type `View Diff`, `Enter`. One file per row, its diff on the right. `Esc` goes back |
| Approve, or ask for changes | `Cmd Shift R` (**Add Review**). Choose the review type **Approve**, **Request changes** or **Comment**, write a comment if you like, `Cmd Enter` sends it |
| Merge | `Cmd K`, type `Squash and Merge`, or the merge your team uses |

Very long file diffs are cut short there; the end of the file says so and offers the full diff on GitHub. For a big change, read it in the browser or with `git diff` in the worktree. Read the tests as well, as with every review. `Cmd K` lists every action on a pull request with its keys.

## 2. A task without leaving your work

When a thought comes up while an agent works:

1. `Hyper Q` opens a small window, wherever you are.
2. Type `Check the price rounding in corner-shop tomorrow`, `Enter`.
3. The window closes and you are back where you were.

## 3. Extensions for your tools

`Cmd Space`, `Store`, `Enter`. Search the tool, `Enter` installs it. The first time you use it, it asks you to sign in.

| If you use | Extension | Command | Key or alias |
|---|---|---|---|
| GitHub | GitHub | My Pull Requests | `Hyper G` |
| Todoist | Todoist | Quick Add Task | `Hyper Q` |
| Things | Things | Quick Add To-Do | `Hyper Q` |
| Linear | Linear | Create Issue | `Hyper U` |
| Jira | Jira | Create Issue | `Hyper U` |
| Slack | Slack | Open Channel | alias `sl` |
| Spotify | Spotify Player | Toggle Play/Pause | alias `pp` |

Only `G`, `Q` and `U` are meant for Raycast. The other Hyper letters belong to workspaces and windows, see [keymap.md](keymap.md). `E`, `M`, `R`, `X` and `4` to `9` stay free for your own ideas.

An alias is typed after `Cmd Space`: `pp`, `Enter`. There is no limit on aliases, so use them for everything else.

## 4. Quicklinks

A quicklink opens an address and can ask for a part of it. `Cmd Space`, `Create Quicklink`, `Enter`. Fill in name and link, `Cmd Enter` saves, then give it an alias.

| Name | Link | Alias |
|---|---|---|
| Localhost | `http://localhost:{argument name="port" default="3000"}` | `lh` |
| Review requests | `https://github.com/pulls/review-requested` | `rr` |

`Cmd Space`, `lh`, `Space`, the port of an agent from the dashboard (`Hyper D`), `Enter`: its app opens in the browser.

## 5. Snippets

A snippet is text Raycast types for you when you type its keyword, in any app. `Cmd Space`, `Create Snippet`, `Enter`. Pick keywords you would never type by accident; a semicolon at the start works well.

| Keyword | Text |
|---|---|
| `;tests` | Run the tests before you commit. If one fails, tell me why instead of changing the test. |
| `;port` | If you start a server, use the port in $PORT. |

## 6. Clipboard history

`Hyper V` shows what you copied earlier, for example the error message from ten minutes ago. It stays on your Mac. In the Raycast settings, **Clipboard History**, **Disabled Applications**: add your password manager, so passwords never end up in the history.

## 7. Back it up

`Cmd Space`, `Export Settings & Data`. The file is encrypted with a passphrase you choose; keep the passphrase in your password manager. On your next Mac, `Import Settings & Data` brings all of this back.
