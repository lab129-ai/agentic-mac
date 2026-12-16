# 8. Let agents arrange your screen

Goal: your agent shows you a document and asks a second agent for a review, and you watch both.

1. Open `corner-shop` with `Hyper O` and start your agent.
2. Ask it:

   ```
   Write a short plan for the login form in docs/login-plan.md. Then show it to me with glow in a pane to the right, and keep the focus here.
   ```

3. The plan appears on the right. `Ctrl B`, `L` takes you there to scroll, `Ctrl B`, `H` back.
4. Tell the agent what to change, for example: `The error message must not say which field was wrong. Update the plan and show it again.`
5. Ask for the same plan in a window of its own:

   ```
   Open docs/login-plan.md in an app on workspace 3.
   ```

   `Hyper 3` shows it, `Hyper Tab` brings you back.
6. Ask for a second opinion:

   ```
   Start a second agent in a new tab, named reviewer, and ask it to review docs/login-plan.md. Tell me what it says.
   ```

7. Watch it: `Ctrl B`, `G`, type `reviewer`, `Enter`. You can type into that tab yourself. `Ctrl B`, `G` and the name of your first agent bring you back.
8. If the reviewer asks for a permission, you answer it, not your first agent.
9. When you are done: `Ctrl B`, `X` closes the pane on the right. Ask your agent to close the reviewer's tab.

**Done when** you changed the plan while reading it beside the conversation, and read what the reviewer found.

Agents may open and move things, but they only close what they opened themselves. If one closes something else, stop it with `Esc`.
