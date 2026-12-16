"""The keymap is the source. Configs, how-to, cheat sheet and exercises must agree with it."""

import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
KEYMAP = (REPO / "docs/keymap.md").read_text()
AEROSPACE = tomllib.loads((REPO / "modules/windows/aerospace.toml").read_text())
HERDR = tomllib.loads((REPO / "modules/agents/herdr.toml").read_text() + (REPO / "modules/agents/herdr-keys.toml").read_text())
HYPER = "cmd-alt-shift-ctrl-"
TEXTS = [p for p in REPO.rglob("*.md") if "corner-shop" not in str(p)] + [REPO / "docs/cheat-sheet.html"]


def hyper_keys():
    return {k.removeprefix(HYPER) for k in AEROSPACE["mode"]["main"]["binding"]}


def test_hyper_keys_sit_in_the_same_place_on_german_and_us_keyboards():
    good = set("abcdefghijklmnopqrstuvwx0123456789") | {"left", "right", "up", "down", "enter", "tab", "space"}
    assert hyper_keys() <= good


def test_option_alone_is_never_bound():
    for mode in AEROSPACE["mode"].values():
        for key in mode["binding"]:
            assert "alt" not in key or key.startswith(HYPER), key
    assert "alt" not in str(HERDR["keys"])
    assert "macos-option-as-alt = false" in (REPO / "modules/terminal/ghostty").read_text()


def test_every_hyper_key_is_in_the_keymap():
    names = {"left": "←", "right": "→", "up": "↑", "down": "↓"}
    rows = " ".join(row for row in KEYMAP.split("## Window mode")[0].splitlines() if row.startswith("|"))
    for key in hyper_keys():
        name = names.get(key, key.capitalize())
        assert re.search(rf"`(Hyper )?{name}`", rows), key


def test_window_mode_has_exactly_the_keys_of_the_keymap():
    part = KEYMAP.split("## Window mode")[1].split("\n## ")[0]
    names = {"←": "left", "→": "right", "↑": "up", "↓": "down"}
    told = {names.get(k, k.lower()) for row in part.splitlines() if row.startswith("|") for k in re.findall("`(.+?)`", row)}
    assert told == set(AEROSPACE["mode"]["window"]["binding"])


def test_free_keys_are_free():
    free = re.search(r"\*\*Free for your own shortcuts:\*\*(.*?)\.", KEYMAP).group(1)
    assert not {k.lower() for k in re.findall("`(.)`", free)} & hyper_keys()


def test_all_texts_use_only_keys_that_exist():
    by_hand = {"o", "v", "space", "g", "q", "u", "e"}  # Raycast, and exercise 7
    names = {"←": "left", "→": "right", "↑": "up", "↓": "down"}
    for text in TEXTS:
        for key in re.findall(r"(?:`|<kbd>)Hyper (\S+?)(?:`|</kbd>)", text.read_text()):
            if key == "." or (key == "M" and text.name.startswith("7-")):
                continue
            assert names.get(key, key.lower()) in hyper_keys() | by_hand, f"{text.name}: Hyper {key}"


def test_links_lead_somewhere():
    for text in TEXTS:
        for link in re.findall(r"\]\((?!http)([^)#]+)", text.read_text()):
            assert (text.parent / link).exists(), f"{text.name}: {link}"
        assert "{{" not in text.read_text(), text.name


def shop(path, code=0):
    r = subprocess.run([sys.executable, "-m", "unittest"], cwd=path, capture_output=True, text=True, check=False)
    assert r.returncode == code, r.stderr


def test_demo_project(tmp_path):
    env = {"PATH": os.environ["PATH"], "HOME": str(tmp_path), "GIT_CONFIG_NOSYSTEM": "1"}
    script = ["/bin/bash", str(REPO / "exercises/new-demo.sh")]
    r = subprocess.run(script, env=env, capture_output=True, text=True, check=False)
    assert r.returncode == 1 and "Git does not know you" in r.stdout
    (tmp_path / ".gitconfig").write_text("[user]\n\tname = Kim\n\temail = kim@example.com\n")
    subprocess.run(script, env=env, check=True, capture_output=True)
    demo = tmp_path / "Projects/corner-shop"
    shop(demo)
    find = "from shop import search; print(len(search('Käse')))"
    out = subprocess.run([sys.executable, "-c", find], cwd=demo, capture_output=True, text=True, check=True).stdout
    assert out == "0\n"  # the bug that exercise 5 is about
    assert subprocess.run(script, env=env, check=False, capture_output=True).returncode == 1  # never overwrites
