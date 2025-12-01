from grpadtolocal.cli import main as cli_main


def test_packaged_preview_outputs_expected_commands(monkeypatch, capsys):
    monkeypatch.setattr("grpadtolocal.cli.main.build_connection", lambda *args, **kwargs: object())
    monkeypatch.setattr("grpadtolocal.cli.main.fetch_group_members", lambda conn, sources: {"userA"})
    monkeypatch.setattr("grpadtolocal.cli.main.get_group_members", lambda target: set())
    monkeypatch.setattr("grpadtolocal.cli.main.apply_sync", lambda *args, **kwargs: (_ for _ in ()).throw(RuntimeError("apply should not run")))

    exit_code = cli_main.main(["--sources", "GroupA", "--target", "localgroup", "--mode", "preview"])
    assert exit_code == 0
    out = capsys.readouterr().out.strip().splitlines()
    assert "usermod -a -G localgroup userA" in out
    assert all("gpasswd -d" not in line for line in out)
