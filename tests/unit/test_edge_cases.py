import pytest

from grpadtolocal.cli import main as cli_main
from grpadtolocal.sync.apply import apply_sync


def test_apply_sync_noop_when_no_changes(monkeypatch):
    monkeypatch.setattr("grpadtolocal.sync.apply.get_group_members", lambda group: {"user1"})
    monkeypatch.setattr("grpadtolocal.sync.apply.group_exists", lambda group: True)
    # Track runner invocations
    calls = []

    def runner(cmd, **kwargs):
        calls.append(cmd)
        return type("R", (), {"returncode": 0, "stderr": ""})()

    apply_sync("localgroup", {"user1"}, extras=[], runner=runner)
    assert calls == []


def test_auth_failure_returns_code_2(monkeypatch):
    class FakeAuthError(Exception):
        pass

    monkeypatch.setattr("grpadtolocal.cli.main.build_connection", lambda *args, **kwargs: (_ for _ in ()).throw(cli_main.AuthenticationError("fail")))
    exit_code = cli_main.main(["--sources", "GroupA", "--target", "localgroup", "--mode", "preview"])
    assert exit_code == 2
