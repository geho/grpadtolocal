import pytest

from grpadtolocal.cli import main as cli_main


def test_preview_mode_does_not_call_apply(monkeypatch, capsys):
    monkeypatch.setattr("grpadtolocal.cli.main.build_connection", lambda *args, **kwargs: object())
    monkeypatch.setattr("grpadtolocal.cli.main.fetch_group_members", lambda conn, sources: {"user1"})
    monkeypatch.setattr("grpadtolocal.cli.main.get_group_members", lambda target: set())

    def fake_apply(*args, **kwargs):
        raise AssertionError("apply should not be called in preview mode")

    monkeypatch.setattr("grpadtolocal.cli.main.apply_sync", fake_apply)

    exit_code = cli_main.main(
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
    assert any("usermod -a -G localgroup user1" in line for line in out)
