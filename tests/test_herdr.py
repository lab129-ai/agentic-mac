"""Work with two agents, using nothing but keys. A separate herdr with a throwaway home; the agents are stand-ins.

Needs herdr, tmux, lazygit and jq; skipped without them.
"""

import json
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
AGENTS = REPO / "modules/agents"
pytestmark = pytest.mark.skipif(
    not all(shutil.which(t) for t in ("herdr", "tmux", "lazygit", "jq")), reason="needs herdr, tmux, lazygit and jq"
)


def wait(check, what, seconds=12):
    end = time.time() + seconds
    while time.time() < end:
        if result := check():
            return result
        time.sleep(0.2)
    raise AssertionError(f"waited in vain for: {what}")


class Herdr:
    def __init__(self, home):
        self.home = home
        self.reports = 0  # herdr ignores a report that is not newer than the last one
        (home / ".zshrc").touch()
        ours = home / ".config/agentic-mac/bin"
        shutil.copytree(AGENTS / "bin", ours)
        config = home / ".config/herdr/config.toml"
        config.parent.mkdir(parents=True)
        text = (AGENTS / "herdr.toml").read_text() + (AGENTS / "herdr-keys.toml").read_text()
        config.write_text(text.replace('delivery = "system"', 'delivery = "herdr"') + "\n[ui.sound]\nenabled = false\n")
        tools = {os.path.dirname(shutil.which(t)) for t in ("herdr", "tmux", "lazygit", "jq", "git")}
        # ~/.local/bin of the throwaway home leads to the real herdr, so the scripts find it
        (home / ".local/bin").mkdir(parents=True)
        (home / ".local/bin/herdr").symlink_to(shutil.which("herdr"))
        self.env = {"HOME": str(home), "PATH": ":".join([*tools, "/usr/bin", "/bin"]), "TERM": "xterm-256color"}
        self.env |= {"SHELL": "/bin/zsh", "LANG": "en_US.UTF-8", "GIT_CONFIG_NOSYSTEM": "1"}
        self.demo = home / "demo"
        self.demo.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        self.git("commit", "-q", "--allow-empty", "-m", "start")
        self.tmux("-f", "/dev/null", "new-session", "-d", "-x", "160", "-y", "45", "-c", str(self.demo), "herdr")
        self.tmux("set", "-g", "prefix", "C-q")
        wait(lambda: self.cli("workspace", "list").get("workspaces"), "herdr to start")

    def run(self, *cmd):
        return subprocess.run(cmd, env=self.env, capture_output=True, text=True, check=False, cwd=self.home)

    def git(self, *args, cwd=None):
        return self.run("git", "-C", str(cwd or self.demo), *args).stdout

    def tmux(self, *args):
        return self.run("tmux", "-S", str(self.home / "tmux"), *args).stdout

    def cli(self, *args):
        out = self.run("herdr", *args).stdout
        return json.loads(out).get("result", {}) if out.startswith("{") else {}

    def keys(self, *keys):
        """Press keys; a longer word is typed."""
        for key in keys:
            literal = [] if len(key) == 1 or key in ("Enter", "Escape", "C-b") else ["-l"]
            self.tmux("send-keys", *literal, key)
            time.sleep(0.4)

    def screen(self):
        return self.tmux("capture-pane", "-p")

    def here(self):
        return next((w["label"] for w in self.cli("workspace", "list").get("workspaces", []) if w["focused"]), None)

    def new_worktree(self, branch):
        self.keys("C-b", "G")
        wait(lambda: "new worktree" in self.screen(), "the worktree dialog")
        self.keys(branch, "Enter")
        wait(lambda: self.here() == branch, f"the workspace {branch}")
        return next(p["pane_id"] for p in self.cli("pane", "list")["panes"] if p["focused"])

    def agent(self, pane, state):
        for s in ("working", state):
            self.reports += 1
            self.cli(
                "pane", "report-agent", pane, "--source", "test", "--agent", "claude", "--state", s, "--seq", str(self.reports)
            )

    def stop(self):
        self.run("herdr", "server", "stop")
        self.tmux("kill-server")


@pytest.fixture
def herdr():
    home = Path(tempfile.mkdtemp(prefix="am", dir="/private/tmp"))  # short: the socket path has a limit
    h = Herdr(home)
    yield h
    h.stop()
    shutil.rmtree(home, ignore_errors=True)


def test_config_is_valid(herdr):
    assert "config: ok" in herdr.run("herdr", "config", "check").stdout


def test_two_agents_from_start_to_clean_up(herdr):
    one = herdr.new_worktree("login-form")
    herdr.keys("C-b", "m")
    wait(lambda: herdr.here() == "demo", "the main project")
    two = herdr.new_worktree("fix-search")
    assert len(herdr.git("worktree", "list").splitlines()) == 3

    # The one that asks comes first, then the one that is done
    herdr.agent(two, "idle")
    herdr.keys("C-b", "m")
    wait(lambda: herdr.here() == "demo", "the main project")
    herdr.agent(one, "idle")
    herdr.agent(two, "blocked")
    for place in ("fix-search", "login-form", "fix-search"):
        herdr.run(str(herdr.home / ".config/agentic-mac/bin/next-agent"))
        assert herdr.here() == place
    herdr.keys("C-b", "a")
    wait(lambda: herdr.here() == "login-form", "the next agent")

    # See the change, commit it, close the view
    folder = herdr.home / ".herdr/worktrees/demo/login-form"
    (folder / "form.txt").write_text("hello\n")
    herdr.keys("C-b", "d")
    wait(lambda: "form.txt" in herdr.screen(), "the diff")
    wait(lambda: "to get started" in herdr.screen(), "the greeting lazygit shows once")
    herdr.keys("Enter")
    herdr.keys("2", "a")
    wait(lambda: herdr.git("diff", "--cached", "--name-only", cwd=folder), "the staged file")
    herdr.keys("c")
    wait(lambda: "Commit summary" in herdr.screen(), "the commit window")
    herdr.keys("add the form", "Enter")
    wait(lambda: "add the form" in herdr.git("log", "--format=%s", cwd=folder), "the commit")
    herdr.keys("q")
    wait(lambda: "Commit" not in herdr.screen(), "the end of the diff view")

    # Remove the worktree, keep the branch, merge it
    herdr.keys("C-b", "C")
    wait(lambda: "delete worktree checkout" in herdr.screen(), "the question")
    herdr.keys("Enter")
    wait(lambda: not folder.exists(), "the folder to go")
    if herdr.here() != "demo":
        herdr.keys("C-b", "m")
        wait(lambda: herdr.here() == "demo", "the main project")
    herdr.keys("git merge login-form", "Enter")
    wait(lambda: (herdr.demo / "form.txt").exists(), "the merge")


def test_clean_up_asks_before_it_deletes_work(herdr):
    herdr.new_worktree("half-done")
    folder = herdr.home / ".herdr/worktrees/demo/half-done"
    (folder / "note.txt").write_text("not committed\n")
    herdr.keys("C-b", "C")
    wait(lambda: "delete worktree checkout" in herdr.screen(), "the question")
    herdr.keys("Enter")
    wait(lambda: "delete anyway" in herdr.screen(), "the warning")
    herdr.keys("Escape")
    assert (folder / "note.txt").exists()
