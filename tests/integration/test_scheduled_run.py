import pytest

from grpadtolocal.cli import main as cli_main


def test_lock_prevents_concurrent_run(monkeypatch, tmp_path):
    lock_file = tmp_path / "sync.lock"
    monkeypatch.setattr("grpadtolocal.cli.main.build_connection", lambda *args, **kwargs: object())
    monkeypatch.setattr("grpadtolocal.cli.main.fetch_group_members", lambda conn, sources: set())
    monkeypatch.setattr("grpadtolocal.cli.main.get_group_members", lambda target: set())
    monkeypatch.setattr("grpadtolocal.cli.main.build_commands", lambda target, add, remove: [])
    monkeypatch.setattr("grpadtolocal.cli.main.apply_sync", lambda *args, **kwargs: None)

    # First run acquires lock and holds it (simulate long-running by not releasing)
    def acquire_and_hold(*args, **kwargs):
        lf = kwargs.get("lock_file")
        if lf:
            lock = cli_main.FileLock(lf)
            lock.acquire()
            return lock
        return None

    # Patch FileLock to keep the lock file open across calls
    monkeypatch.setattr("grpadtolocal.cli.main.FileLock", cli_main.FileLock)

    first_lock = cli_main.FileLock(str(lock_file))
    first_lock.acquire()

    exit_code2 = cli_main.main(
        ["--sources", "GroupA", "--target", "localgroup", "--mode", "preview", "--lock-file", str(lock_file)]
    )
    assert exit_code2 == 4

    first_lock.release()
