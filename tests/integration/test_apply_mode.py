from types import SimpleNamespace

import pytest

from grpadtolocal.sync.apply import apply_sync, build_commands


class DummyRunner:
    def __init__(self):
        self.calls = []

    def __call__(self, cmd, check=False, capture_output=True, text=True):
        self.calls.append(cmd)
        return SimpleNamespace(returncode=0, stderr="")


def test_apply_mode_executes_expected_commands(monkeypatch):
    # Stub local group state
    monkeypatch.setattr("grpadtolocal.sync.apply.get_group_members", lambda group: {"user2"})
    monkeypatch.setattr("grpadtolocal.sync.apply.group_exists", lambda group: True)

    runner = DummyRunner()
    apply_sync("localgroup", {"user1", "user2"}, extras={"extra1"}, runner=runner)

    # user2 already present; user1 + extra1 should be added
    expected = [
        ["usermod", "-a", "-G", "localgroup", "extra1"],
        ["usermod", "-a", "-G", "localgroup", "user1"],
    ]
    assert runner.calls == expected


def test_build_commands_creates_group_when_missing(monkeypatch):
    monkeypatch.setattr("grpadtolocal.sync.apply.group_exists", lambda group: False)
    cmds = build_commands("localgroup", {"user1"}, {"user2"})
    assert cmds[0] == ["groupadd", "localgroup"]
