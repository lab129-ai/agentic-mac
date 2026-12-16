# 3. Open a project

Goal: from anywhere into a project.

1. Make the practice project, if you have not yet: `./exercises/new-demo.sh`.
2. `Hyper B`, so that you start somewhere else.
3. `Hyper O`, type `corner`, `Enter`. The project opens in herdr, and in your editor if you have Zed, VS Code or Cursor.
4. Type `python3 -m unittest`, `Enter`. Three tests pass.
5. `Ctrl B`, `V`. The pane splits. Start the shop there: `PORT=3000 python3 shop.py`.
6. Look at http://localhost:3000 with `Hyper B`.
7. `Hyper T`, then `Ctrl C` stops the shop. `Ctrl B`, `X`, `Enter` closes the pane.

**Done when** you opened the project and saw the shop in the browser.

Something else uses port 3000? `Cmd Space`, `kp`, `3000`, `Enter`. This ends the program that uses it.
