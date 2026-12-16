# 6. Review and merge

Goal: read what the agents did, take it over, tidy up. You need the two branches from exercise 5.

1. `Hyper A`, or `Ctrl B`, `G` and then `/` to search, brings you to `fix-search`.
2. See everything the branch changes: `git diff main...fix-search`. Read the test first. Does it really use an umlaut?
3. Something is wrong? Tell the agent. It still knows the task.
4. `Ctrl B`, `M`, back to the main project. `git branch --show-current` says `main`.
5. `git merge fix-search`, then `python3 -m unittest`.
6. Only now the second one: read `git diff main...login-form`, then `git merge login-form`, then test again.
   If Git reports a conflict, ask an agent to solve it, and read the result.
7. `cr clean`. It asks for each worktree: `Y`, `Enter`. It keeps what is not committed or not merged and says so.

Without `cr`: in the worktree `Ctrl B`, `Shift C`, `Enter`, then `git branch -d` in the main project. **Careful:** if herdr says there are changes that are not committed, press `Esc`. A second `Enter` would delete them.

**Done when** `main` has both changes, all tests pass, and `git worktree list` shows one line.
