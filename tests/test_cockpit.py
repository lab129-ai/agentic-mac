"""The cockpit screen with an invented herdr. What matters most: Y never reaches the wrong agent."""

import asyncio
import importlib.util
import json
from pathlib import Path

import pytest

pytest.importorskip("textual")
SOURCE = Path(__file__).resolve().parents[1] / "modules/cockpit/bin/cr-hq.py"
spec = importlib.util.spec_from_file_location("cr_hq", SOURCE)
hq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hq)


class Fleet:
    """Answers like the herdr command and remembers what was sent."""

    def __init__(self):
        self.sent = []
        self.agents = {
            "w1:p1": {"name": "login-form", "state": "blocked", "seq": 5, "screen": "Run the tests?"},
            "w2:p1": {"name": "fix-search", "state": "working", "seq": 6, "screen": "thinking"},
            "w3:p1": {"name": "sort-by-price", "state": "blocked", "seq": 7, "screen": "Delete old.txt?"},
        }

    def run(self, *cmd, cwd=None, timeout=5):
        if cmd[:3] == ("herdr", "workspace", "list"):
            spaces = [{"workspace_id": k[:2], "label": a["name"]} for k, a in self.agents.items()]
            return 0, json.dumps({"result": {"workspaces": spaces}})
        if cmd[:3] == ("herdr", "agent", "list"):
            rows = [
                {"pane_id": k, "workspace_id": k[:2], "agent": "claude", "cwd": "/x", "agent_status": a["state"]}
                | {"state_change_seq": a["seq"]}
                for k, a in self.agents.items()
            ]
            return 0, json.dumps({"result": {"agents": rows}})
        if cmd[:3] == ("herdr", "pane", "read"):
            return 0, self.agents[cmd[3]]["screen"]
        if cmd[0] == "git":
            return 1, ""
        self.sent.append(cmd)
        return 0, ""


@pytest.fixture
def fleet(monkeypatch):
    f = Fleet()
    monkeypatch.setattr(hq, "run", f.run)
    monkeypatch.setattr(hq, "READ_FIRST", 0)
    return f


def play(scene):
    async def main():
        app = hq.Cockpit()
        async with app.run_test(size=(160, 40)) as pilot:
            await settle(app, pilot)
            await scene(app, pilot)

    asyncio.run(main())


async def settle(app, pilot):
    for _ in range(3):
        await app.workers.wait_for_complete()
        await pilot.pause()


async def press(app, pilot, *keys):
    await pilot.press(*keys)
    await settle(app, pilot)


def names(app):
    return [r.name for r in app.rows.values()]


def test_those_that_ask_come_first(fleet):
    async def scene(app, pilot):
        assert names(app) == ["login-form", "sort-by-price", "fix-search"]

    play(scene)


def test_approve_goes_to_the_agent_on_the_screen(fleet):
    async def scene(app, pilot):
        await press(app, pilot, "down", "y")
        assert fleet.sent == [("herdr", "pane", "send-keys", "w3:p1", "enter")]

    play(scene)


def test_approve_stays_with_the_agent_when_the_list_is_sorted_anew(fleet):
    async def scene(app, pilot):
        await press(app, pilot, "down")  # sort-by-price, second row
        fleet.agents["w2:p1"] |= {"state": "blocked", "seq": 9}  # fix-search now comes first
        app.reload()
        await settle(app, pilot)
        assert names(app)[0] == "fix-search"
        assert app.selected == "w3:p1"
        await press(app, pilot, "y")
        assert fleet.sent == [("herdr", "pane", "send-keys", "w3:p1", "enter")]

    play(scene)


@pytest.mark.parametrize(
    "change",
    [
        {"state": "working", "seq": 8},  # answered somewhere else
        {"seq": 8, "screen": "Run the tests?"},  # asks again, with the same words
        {"screen": "Delete everything?"},  # another question
    ],
)
def test_nothing_is_sent_when_the_question_changed(fleet, change):
    async def scene(app, pilot):
        assert app.selected == "w1:p1"
        fleet.agents["w1:p1"] |= change  # the screen does not know it yet
        await press(app, pilot, "y")
        assert fleet.sent == []

    play(scene)


def test_nothing_is_sent_when_the_agent_is_gone(fleet):
    async def scene(app, pilot):
        del fleet.agents["w1:p1"]
        await press(app, pilot, "y")
        assert fleet.sent == []
        assert app.selected != "w1:p1"

    play(scene)


def test_a_question_that_just_appeared_cannot_be_approved(fleet, monkeypatch):
    monkeypatch.setattr(hq, "READ_FIRST", 60)

    async def scene(app, pilot):
        await press(app, pilot, "y")
        assert fleet.sent == []

    play(scene)


def test_approve_needs_the_question_on_the_screen(fleet):
    async def scene(app, pilot):
        await press(app, pilot, "d", "y")  # shows the changes, not the question
        assert fleet.sent == []
        fleet.agents["w1:p1"]["state"] = "done"
        await press(app, pilot, "d", "r", "y")
        assert fleet.sent == []

    play(scene)


def test_enter_goes_there_and_approves_nothing(fleet):
    async def scene(app, pilot):
        await press(app, pilot, "down", "enter")
        assert fleet.sent == [("herdr", "agent", "focus", "w3:p1")]

    play(scene)


def test_a_prompt_is_not_sent_into_a_question(fleet):
    async def scene(app, pilot):
        await press(app, pilot, "p")
        assert not isinstance(app.screen, hq.Tell)
        await press(app, pilot, "down", "down", "p")
        await press(app, pilot, "g", "o", "enter")
        assert fleet.sent == [("herdr", "agent", "prompt", "w2:p1", "go")]

    play(scene)
