# 5. Two agents at once

Goal: two agents work on the same project and do not get in each other's way.

Each one gets a Git worktree: its own folder, its own branch.

1. Open `corner-shop` with `Hyper O`.
2. Start the first one:

   ```sh
   cr new login-form "Build the login form described in docs/login.md. Add tests. Commit when they pass."
   ```

3. Start the second one. `-x` takes Codex, `-a` Antigravity, `-c` Claude Code:

   ```sh
   cr new fix-search "The search finds nothing if the word contains an umlaut, for example Käse. Write a test that shows it, then fix it. Commit when the tests pass."
   ```

4. `Hyper D`. You see both, with their ports. `↓` shows the other one, `D` what it has changed, `D` again its terminal.
5. `Hyper B`. Do something else.
6. `Hyper A`, again and again, whenever one of them needs you. The one with a question comes first.

**Done when** both agents have committed. `git log --oneline --all` shows it.

Without `cr`: `Ctrl B`, `Shift G`, type the name, `Enter`, start your agent and give it the task and a port. `Ctrl B`, `M` takes you back to the main project for the next one.
