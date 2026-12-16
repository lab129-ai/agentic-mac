"""cr with a separate herdr and a throwaway home: worktrees, ports, and clean, which must never lose work."""

import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest
from test_herdr import Herdr, pytestmark, wait  # noqa: F401  same tools needed

CR = Path(__file__).resolve().parents[1] / "modules/cockpit/bin/cr"


@pytest.fixture
def herdr():
    home = Path(tempfile.mkdtemp(prefix="am", dir="/private/tmp"))
    h = Herdr(home)
    # A stand-in agent: herdr cannot start it, so cr new stops after worktree and port
    (home / ".local/bin/claude").write_text("#!/bin/bash\nexec cat\n")
    (home / ".local/bin/claude").chmod(0o755)
    h.env["PATH"] = f"{home / '.local/bin'}:{h.env['PATH']}"
    yield h
    h.stop()
    shutil.rmtree(home, ignore_errors=True)


def cr(h, *args, cwd=None, answer=None, code=None):
    r = subprocess.run(
        [str(CR), *args], env=h.env, cwd=cwd or h.demo, capture_output=True, text=True, check=False, input=answer, timeout=120
    )
    if code is not None:
        assert r.returncode == code, r.stdout + r.stderr
    return r.stdout + r.stderr


def tree(h, name):
    return h.home / ".herdr/worktrees/demo" / name


def port(h, name):
    git_dir = h.git("rev-parse", "--absolute-git-dir", cwd=tree(h, name)).strip()
    return int(Path(git_dir, "agentic-mac-port").read_text())


def new(h, name, cwd=None):
    out = cr(h, "new", "-c", name, cwd=cwd)
    assert tree(h, name).is_dir(), out
    return out


def commit(h, name, file):
    (tree(h, name) / file).write_text("x\n")
    h.git("add", file, cwd=tree(h, name))
    h.git("commit", "-q", "-m", file, cwd=tree(h, name))


def test_new_makes_a_worktree_herdr_knows(herdr):
    new(herdr, "login-form")
    assert herdr.git("branch", "--show-current", cwd=tree(herdr, "login-form")).strip() == "login-form"
    assert "login-form" in [w["label"] for w in herdr.cli("workspace", "list")["workspaces"]]
    assert herdr.git("status", "--porcelain", cwd=tree(herdr, "login-form")) == ""  # the port file is not in the project


def test_new_works_from_inside_a_worktree(herdr):
    new(herdr, "login-form")
    new(herdr, "fix-search", cwd=tree(herdr, "login-form"))
    assert herdr.git("merge-base", "main", "fix-search").strip() == herdr.git("rev-parse", "main").strip()


def test_ports_never_collide(herdr):
    names = ["a", "b", "c", "d", "e", "f"]
    for name in names:
        new(herdr, name)
    ports = [port(herdr, n) for n in names]
    assert len(set(ports)) == len(ports)
    assert all(3100 <= p <= 3990 and p % 10 == 0 for p in ports)


def test_a_busy_port_is_skipped(herdr):
    import socket

    first = Path(tempfile.mkdtemp(dir=herdr.home))
    # the same name always starts at the same port, so find it, take it, and ask again
    new(herdr, "probe")
    wanted = port(herdr, "probe")
    cr(herdr, "clean", answer="")  # nothing merged, nothing removed
    herdr.run("herdr", "worktree", "remove", "--workspace", herdr.cli("workspace", "list")["workspaces"][-1]["workspace_id"])
    herdr.git("branch", "-D", "probe")
    with socket.socket() as s:
        s.bind(("127.0.0.1", wanted))
        s.listen()
        new(herdr, "probe")
        assert port(herdr, "probe") != wanted
    shutil.rmtree(first)


def test_bad_names_are_refused(herdr):
    assert "cannot be a name" in cr(herdr, "new", "Login Form", code=1)
    assert "cannot be a name" in cr(herdr, "new", "../x", code=1)


def test_clean_removes_only_what_is_merged(herdr):
    for name in ("merged", "unmerged", "dirty", "fresh", "untracked"):
        new(herdr, name)
    commit(herdr, "merged", "a.txt")
    herdr.git("merge", "-q", "merged")
    commit(herdr, "unmerged", "b.txt")
    commit(herdr, "dirty", "c.txt")
    herdr.git("merge", "-q", "dirty")
    (tree(herdr, "dirty") / "c.txt").write_text("changed, not committed\n")
    commit(herdr, "untracked", "d.txt")
    herdr.git("merge", "-q", "untracked")
    (tree(herdr, "untracked") / "new.txt").write_text("not in git\n")

    out = cr(herdr, "clean", answer="y\n" * 10)
    assert not tree(herdr, "merged").exists()
    assert "merged" not in herdr.git("branch", "--list", "merged")
    for name, why in [
        ("unmerged", "not merged"),
        ("dirty", "changes are not committed"),
        ("fresh", "nothing was committed"),
        ("untracked", "changes are not committed"),
    ]:
        assert tree(herdr, name).exists(), name
        assert f"keep    {name}: {why}" in out
    assert (tree(herdr, "dirty") / "c.txt").read_text() == "changed, not committed\n"


def test_clean_asks_and_no_means_no(herdr):
    new(herdr, "done")
    commit(herdr, "done", "a.txt")
    herdr.git("merge", "-q", "done")
    cr(herdr, "clean", answer="n\n")
    assert tree(herdr, "done").exists()
    assert herdr.git("branch", "--list", "done").strip()


def test_clean_keeps_a_branch_that_moved_on(herdr):
    new(herdr, "late")
    commit(herdr, "late", "a.txt")
    herdr.git("merge", "-q", "late")
    tip = herdr.git("rev-parse", "late").strip()
    # someone else commits on the branch after the check, before the yes
    script = f"git -C {tree(herdr, 'late')} commit -q --allow-empty -m late >/dev/null 2>&1; echo y"
    answer = subprocess.run(["/bin/bash", "-c", script], env=herdr.env, capture_output=True, text=True, check=True).stdout
    cr(herdr, "clean", answer=answer)
    assert herdr.git("rev-parse", "late").strip() != tip
    assert herdr.git("branch", "--list", "late").strip()


def test_go_finds_an_agent_by_part_of_its_name(herdr):
    new(herdr, "login-form")
    pane = next(p["pane_id"] for p in herdr.cli("pane", "list")["panes"] if "login-form" in (p.get("cwd") or ""))
    herdr.cli("pane", "report-agent", pane, "--source", "t", "--agent", "claude", "--state", "idle", "--seq", "1")
    cr(herdr, "go", "login", code=0)
    wait(lambda: herdr.here() == "login-form", "login-form in front")
    assert "no agent matches" in cr(herdr, "go", "nothing", code=1)
