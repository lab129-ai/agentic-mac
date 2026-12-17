"""setup.sh on a throwaway home. Homebrew is a fake, so nothing on this Mac changes.

Run: uvx pytest -q tests
"""

import json
import os
import plistlib
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
MODULES = ["base", "hyper", "windows", "launcher", "terminal", "agents", "cockpit"]

FAKE_BREW = """#!/bin/bash
# Remembers what was installed; "list" answers from that.
case "$1" in
  list) grep -qx -- "$2 $3" "$HOME/../brewed" ;;
  install) echo "$2 ${3##*/}" >> "$HOME/../brewed" ;;
esac
"""
KARABINER = {
    "global": {"show_in_menu_bar": False},
    "profiles": [
        {"name": "Other", "selected": False},
        {
            "name": "Mine",
            "selected": True,
            "complex_modifications": {"rules": [{"description": "my rule", "manipulators": []}]},
            "virtual_hid_keyboard": {"keyboard_type_v2": "iso"},
        },
    ],
}


class Mac:
    def __init__(self, tmp):
        self.home = tmp / "home"
        self.bin = tmp / "bin"
        self.apps = tmp / "apps"
        self.brewed = tmp / "brewed"
        for d in (self.home, self.bin, self.apps):
            d.mkdir()
        self.brewed.touch()
        self.fake("brew", FAKE_BREW)
        self.fake("profiles", "#!/bin/bash\necho 'MDM enrollment: No'\n")

    def fake(self, name, text):
        (self.bin / name).write_text(text)
        (self.bin / name).chmod(0o755)

    def app(self, name, bundle_id):
        contents = self.apps / f"{name}.app/Contents"
        contents.mkdir(parents=True)
        (contents / "Info.plist").write_bytes(plistlib.dumps({"CFBundleIdentifier": bundle_id}))

    def write(self, name, text):
        path = self.home / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def read(self, name):
        return (self.home / name).read_text()

    def setup(self, *args, code=0):
        env = {
            "HOME": str(self.home),
            "PATH": f"{self.bin}:/usr/bin:/bin:/usr/sbin:/sbin",
            "AGENTIC_MAC_APPS": str(self.apps),
            "TMPDIR": str(self.home.parent),
            "GIT_CONFIG_NOSYSTEM": "1",
        }
        cmd = ["/bin/bash", str(REPO / "setup.sh"), *args]
        r = subprocess.run(cmd, check=False, env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL, cwd=self.home)
        assert r.returncode == code, f"{args}\n{r.stdout}\n{r.stderr}"
        return r.stdout + r.stderr

    def apply_all(self, *args):
        # Karabiner asks for a password, so a person installs it first
        with self.brewed.open("a") as f:
            f.write("--cask karabiner-elements\n")
        self.fake("claude", "#!/bin/bash\n")  # at least one agent
        return self.setup("apply", *MODULES, *args)

    def snapshot(self):
        """Every file in the home folder, except our own state."""
        out = {}
        for p in sorted(self.home.rglob("*")):
            name = str(p.relative_to(self.home))
            if name.startswith(".local/state"):
                continue
            if p.is_symlink():
                out[name] = ("link", os.readlink(p))
            elif p.is_file():
                out[name] = (oct(p.stat().st_mode & 0o777), p.read_bytes())
        return out


@pytest.fixture
def mac(tmp_path):
    return Mac(tmp_path)


def lived_in(mac):
    """A Mac that somebody has used for a while."""
    mac.write(".zshrc", "export MINE=1\nalias ll='ls -l'")  # no newline at the end
    mac.write(".config/karabiner/karabiner.json", json.dumps(KARABINER))
    mac.write(".config/ghostty/config", "font-size = 20\n")
    mac.write(".config/herdr/config.toml", '[theme]\nname = "nord"\n')
    mac.write(".gitconfig", "[init]\n\tdefaultBranch = trunk\n")
    mac.write("dotfiles/aerospace.toml", "config-version = 2\n")
    (mac.home / ".aerospace.toml").symlink_to("dotfiles/aerospace.toml")


# --- plan ---------------------------------------------------------------------------------------


@pytest.mark.parametrize("used", [False, True])
def test_plan_changes_nothing(mac, used):
    if used:
        lived_in(mac)
    before = mac.snapshot()
    out = mac.setup("plan")
    assert mac.snapshot() == before
    assert not (mac.home / ".local").exists()
    assert mac.brewed.read_text() == ""
    assert "Nothing was changed" in out


def test_plan_names_every_file_that_apply_writes(mac):
    plan = mac.setup("plan")
    mac.apply_all()
    for name in mac.snapshot():
        assert f"~/{name}" in plan or name == ".gitconfig", name


def test_plan_works_without_homebrew(mac):
    (mac.bin / "brew").unlink()
    r = subprocess.run(["/bin/ls", "/opt/homebrew/bin/brew"], check=False, capture_output=True)
    if r.returncode == 0:
        pytest.skip("this Mac has Homebrew in its usual place")
    assert "install Homebrew" in mac.setup("plan")


# --- apply, check, undo -------------------------------------------------------------------------


@pytest.mark.parametrize("used", [False, True])
def test_undo_brings_everything_back(mac, used):
    if used:
        lived_in(mac)
    before = mac.snapshot()
    mac.apply_all("--replace")
    assert mac.snapshot() != before
    out = mac.setup("undo")
    after = mac.snapshot()
    if used:  # same content, maybe laid out differently
        k = ".config/karabiner/karabiner.json"
        assert json.loads(after.pop(k)[1]) == json.loads(before.pop(k)[1])
        assert after.pop(".zshrc")[1].strip() == before.pop(".zshrc")[1].strip()
    after.pop(".gitconfig", None) if not used else None  # git leaves an empty file
    assert after == before
    assert "brew uninstall --cask ghostty" in out


def test_apply_twice_changes_nothing_more(mac):
    lived_in(mac)
    mac.apply_all("--replace")
    first, brewed = mac.snapshot(), mac.brewed.read_text()
    mac.setup("apply", *MODULES)
    assert mac.snapshot() == first
    assert mac.brewed.read_text() == brewed


def test_check_before_and_after(mac):
    assert "not in place" in mac.setup("check", code=1)
    mac.apply_all()
    assert "!!" not in mac.setup("check")
    mac.setup("undo", "terminal")
    out = mac.setup("check", code=1)
    assert "our block is not in ~/.zshrc" in out


def test_undo_one_module_leaves_the_others(mac):
    mac.apply_all()
    mac.setup("undo", "windows")
    assert not (mac.home / ".aerospace.toml").exists()
    assert (mac.home / ".config/herdr/config.toml").exists()


def test_undo_without_apply(mac):
    assert "Nothing to undo" in mac.setup("undo")


def test_apply_undo_apply_undo(mac):
    lived_in(mac)
    mac.apply_all("--replace")
    mac.setup("undo")
    (mac.home / "dotfiles/aerospace.toml").write_text("changed later\n")
    mac.apply_all("--replace")
    mac.setup("undo")
    assert mac.read(".aerospace.toml") == "changed later\n"


# --- your own files -----------------------------------------------------------------------------


def test_existing_files_keep_their_content(mac):
    lived_in(mac)
    mac.apply_all("--replace")
    assert mac.read(".zshrc").startswith("export MINE=1\nalias ll='ls -l'\n# >>> agentic-mac")
    assert mac.read(".config/ghostty/config") == "font-size = 20\n"
    assert mac.read(".config/herdr/config.toml").startswith('[theme]\nname = "nord"\n')
    assert "next_agent" in mac.read(".config/herdr/config.toml")
    assert "trunk" in mac.read(".gitconfig")
    assert mac.read("dotfiles/aerospace.toml") == "config-version = 2\n"


def test_aerospace_config_is_never_replaced_silently(mac):
    mac.write(".aerospace.toml", "mine\n")
    assert "REPLACE your ~/.aerospace.toml" in mac.setup("plan", "windows")
    assert "--replace" in mac.setup("apply", "windows", code=1)
    assert mac.read(".aerospace.toml") == "mine\n"


def test_a_link_in_zshrc_stays_a_link(mac):
    mac.write("dotfiles/zshrc", "mine\n")
    (mac.home / ".zshrc").symlink_to("dotfiles/zshrc")
    mac.setup("apply", "terminal")
    assert (mac.home / ".zshrc").is_symlink()
    mac.setup("undo")
    assert (mac.home / ".zshrc").is_symlink()
    assert mac.read("dotfiles/zshrc") == "mine\n"


def test_what_you_changed_after_apply_is_kept(mac):
    mac.setup("apply", "windows", "terminal")
    with (mac.home / ".aerospace.toml").open("a") as f:
        f.write("# my idea\n")
    with (mac.home / ".zshrc").open("a") as f:
        f.write("alias x=y\n")
    mac.setup("undo")
    assert "# my idea" in mac.read(".aerospace.toml.yours")
    assert mac.read(".zshrc") == "alias x=y\n"


def test_own_herdr_keys_are_left_alone(mac):
    mac.write(".config/herdr/config.toml", '[keys]\nprefix = "ctrl+a"\n')
    out = mac.setup("apply", "agents")
    assert mac.read(".config/herdr/config.toml") == '[keys]\nprefix = "ctrl+a"\n'
    assert 'next_agent = "prefix+a"' in out


# --- hyper --------------------------------------------------------------------------------------


def karabiner(mac, config):
    mac.write(".config/karabiner/karabiner.json", json.dumps(config))
    with mac.brewed.open("a") as f:
        f.write("--cask karabiner-elements\n")


def profile(mac, n=0):
    return json.loads(mac.read(".config/karabiner/karabiner.json"))["profiles"][n]


def test_hyper_goes_into_the_selected_profile(mac):
    karabiner(mac, KARABINER)
    mac.setup("apply", "hyper")
    assert profile(mac, 0) == {"name": "Other", "selected": False}
    assert [r["description"][:11] for r in profile(mac, 1)["complex_modifications"]["rules"]] == ["my rule", "agentic-mac"]
    assert profile(mac, 1)["virtual_hid_keyboard"] == {"keyboard_type_v2": "iso"}


def caps_to(*modifiers, key="left_shift"):
    move = {"type": "basic", "from": {"key_code": "caps_lock"}, "to": [{"key_code": key, "modifiers": list(modifiers)}]}
    return {"profiles": [{"selected": True, "complex_modifications": {"rules": [{"manipulators": [move]}]}}]}


def test_an_existing_hyper_rule_is_enough(mac):
    mine = caps_to("left_command", "left_control", "left_option")
    karabiner(mac, mine)
    assert "already makes Caps Lock Hyper" in mac.setup("apply", "hyper")
    assert json.loads(mac.read(".config/karabiner/karabiner.json")) == mine


@pytest.mark.parametrize(
    "mine",
    [
        caps_to(key="escape"),
        {"profiles": [{"selected": True, "simple_modifications": [{"from": {"key_code": "caps_lock"}, "to": []}]}]},
    ],
)
def test_another_use_of_caps_lock_is_left_alone(mac, mine):
    karabiner(mac, mine)
    assert "already uses Caps Lock" in mac.setup("apply", "hyper")
    assert json.loads(mac.read(".config/karabiner/karabiner.json")) == mine


def test_a_broken_karabiner_file_stops(mac):
    karabiner(mac, {})
    mac.write(".config/karabiner/karabiner.json", "{ broken")
    assert "not valid JSON" in mac.setup("apply", "hyper", code=1)
    assert mac.read(".config/karabiner/karabiner.json") == "{ broken"


def test_password_is_left_to_the_person(mac):
    out = mac.setup("apply", "hyper", code=3)
    assert "brew install --cask karabiner-elements" in out
    assert not (mac.home / ".config/karabiner").exists()


# --- windows, launcher, guards ------------------------------------------------------------------


def test_only_apps_that_are_there_get_a_place(mac):
    mac.app("Zed", "dev.zed.Zed")
    mac.app("Slack", "com.tinyspeck.slackmacgap")
    assert "Hyper C  Zed" in mac.setup("plan", "windows")
    mac.setup("apply", "windows")
    config = mac.read(".aerospace.toml")
    assert "if.app-id = 'dev.zed.Zed'\nrun = 'move-node-to-workspace C'" in config
    assert "Obsidian" not in config


def test_a_new_app_is_picked_up(mac):
    mac.setup("apply", "windows")
    mac.app("Zed", "dev.zed.Zed")
    mac.setup("apply", "windows")  # no --replace: the file is ours
    assert "dev.zed.Zed" in mac.read(".aerospace.toml")


def test_apps_installed_without_homebrew_are_not_installed_again(mac):
    mac.app("Ghostty", "com.mitchellh.ghostty")
    mac.setup("apply", "terminal")
    assert "ghostty" not in mac.brewed.read_text()


def test_projects_folder_is_remembered(mac):
    mac.setup("apply", "launcher", "--projects", "~/code")
    mac.setup("apply", "launcher")
    assert mac.read(".config/agentic-mac/projects") == f"{mac.home}/code\n"


def test_company_mac_needs_a_yes(mac):
    mac.fake("profiles", "#!/bin/bash\necho 'MDM enrollment: Yes (User Approved)'\n")
    assert "managed by a company" in mac.setup("plan")
    assert "managed by a company" in mac.setup("apply", "terminal", code=1)
    assert mac.snapshot() == {}
    mac.setup("apply", "terminal", "--company-mac-ok")


def test_failed_install_stops(mac):
    mac.fake("brew", '#!/bin/bash\n[ "$1" != list ] && echo "no network" && exit 1\nexit 1\n')
    assert "no network" in mac.setup("apply", "terminal", code=1)
    assert not (mac.home / ".zshrc").exists()


@pytest.mark.parametrize("args", [["apply"], ["apply", "nonsense"], ["plan", "--what"]])
def test_wrong_use_is_refused(mac, args):
    mac.setup(*args, code=1)
    assert mac.snapshot() == {}


FAKE_HERDR = """#!/bin/bash
# Integrations only. Remembers what was installed.
list="$HOME/../integrations"
case "$1 $2" in
  "integration status")
    for t in claude codex antigravity-cli; do
      if grep -qx "$t" "$list" 2>/dev/null; then echo "$t: installed (x)"; else echo "$t: not installed (x)"; fi
    done
    echo "pi: outdated (v1 < v2) (x)" ;;
  "integration install")
    if [ "$3" = codex ] && [ ! -d "$HOME/.codex" ]; then echo "codex config directory not found" >&2; exit 1; fi
    echo "$3" >> "$list" ;;
  "integration uninstall") grep -vx "$3" "$list" > "$list.new"; mv "$list.new" "$list" ;;
esac
"""


def test_herdr_integrations_for_installed_agents_and_back(mac):
    mac.fake("herdr", FAKE_HERDR)
    mac.fake("codex", "#!/bin/bash\n")
    mac.fake("agy", "#!/bin/bash\n")
    (mac.home / ".codex").mkdir()
    (mac.home.parent / "integrations").write_text("claude\n")  # yours, from before
    out = mac.setup("apply", "agents")
    assert "herdr integration install codex" in out
    assert (mac.home.parent / "integrations").read_text() == "claude\ncodex\nantigravity-cli\n"
    assert "!!" not in mac.setup("check", "agents")
    mac.setup("undo", "agents")
    assert (mac.home.parent / "integrations").read_text() == "claude\n"


def test_every_agent_gets_the_herdr_guide(mac):
    mac.setup("apply", "agents")
    for folder in (".claude/skills", ".agents/skills"):
        assert "Close only what you opened" in mac.read(f"{folder}/herdr-at-work/SKILL.md")
    mac.setup("undo", "agents")
    assert not (mac.home / ".claude").exists()


def test_an_agent_that_never_ran_does_not_stop_the_setup(mac):
    mac.fake("herdr", FAKE_HERDR)
    mac.fake("codex", "#!/bin/bash\n")
    out = mac.setup("apply", "agents")
    assert "Start codex once, then run this module again" in out
    assert (mac.home / ".config/herdr/config.toml").exists()


def test_at_least_one_agent_is_needed(mac):
    mac.fake("herdr", FAKE_HERDR)
    assert "Install at least one of claude, codex or agy" in mac.setup("apply", "agents")
    assert "no agent found" in mac.setup("check", "agents", code=1)
