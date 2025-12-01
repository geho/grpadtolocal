from types import SimpleNamespace

import pytest

from grpadtolocal.cli.main import main


class DummyConn:
    def __init__(self, members):
        self.members = members

    def __repr__(self):
        return f"<DummyConn members={self.members}>"


def test_preview_outputs_add_and_remove_commands(monkeypatch, capsys):
    # Fake AD fetch returns user1/user2
    monkeypatch.setattr("grpadtolocal.cli.main.build_connection", lambda *args, **kwargs: DummyConn({"user1", "user2"}))
    monkeypatch.setattr("grpadtolocal.cli.main.fetch_group_members", lambda conn, sources: {"user1", "user2"})
    # Local group has only user1
    monkeypatch.setattr("grpadtolocal.cli.main.get_group_members", lambda target: {"user1"})
    # Avoid touching real apply
    monkeypatch.setattr("grpadtolocal.cli.main.apply_sync", lambda *args, **kwargs: (_ for _ in ()).throw(RuntimeError("should not apply")))

    exit_code = main(
        [
            "--sources",
            "GroupA",
            "--target",
            "localgroup",
            "--mode",
            "preview",
        ]
    )
    assert exit_code == 0
    out = capsys.readouterr().out.strip().splitlines()
    # Expect add command for user2, no removes
    assert "usermod -a -G localgroup user2" in out
    assert all("gpasswd -d" not in line for line in out)


def test_preview_reports_no_changes_when_synced(monkeypatch, capsys):
    monkeypatch.setattr("grpadtolocal.cli.main.build_connection", lambda *args, **kwargs: DummyConn(set()))
    monkeypatch.setattr("grpadtolocal.cli.main.fetch_group_members", lambda conn, sources: {"user1"})
    monkeypatch.setattr("grpadtolocal.cli.main.get_group_members", lambda target: {"user1"})
    monkeypatch.setattr("grpadtolocal.cli.main.build_commands", lambda target, add, remove: [])
    exit_code = main(
        [
            "--sources",
            "GroupA",
            "--target",
            "localgroup",
            "--mode",
            "preview",
        ]
    )
    assert exit_code == 0
    out = capsys.readouterr().out.strip().splitlines()
    assert out == []
