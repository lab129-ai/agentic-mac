# 7. Your own shortcut

Goal: make the setup yours. `Hyper E` shall open the calculator.

1. Open `~/.aerospace.toml` in your editor.
2. Find the line `# Agents` and add above it:

   ```toml
   cmd-alt-shift-ctrl-e = 'exec-and-forget open -a Calculator'
   ```

3. Save. AeroSpace loads the file by itself.
4. `Hyper E`.

Free keys: `E` `M` `R` `X` and `4` to `9`. `G` `Q` `U` are meant for [Raycast](../docs/raycast.md). Leave out `Y`, `Z` and punctuation, they sit in different places on German and US keyboards. Never bind Option alone: on a German keyboard it types `@` and brackets.

Or ask your agent: "Read docs/keymap.md and put my notes app on Hyper M."

`./setup.sh apply windows` writes our version again. Yours is then beside it as `.aerospace.toml.yours`.

**Done when** your key works.
