import errno
import fcntl
import os
from pathlib import Path
from typing import Optional


class LockAcquisitionError(RuntimeError):
    """Raised when a lock cannot be acquired."""


class FileLock:
    """
    Simple file lock to prevent concurrent runs (advisory locking).
    """

    def __init__(self, path: str):
        self.path = Path(path)
        self.handle: Optional[object] = None

    def acquire(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.handle = open(self.path, "a+")
        try:
            fcntl.flock(self.handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            self.handle.close()
            self.handle = None
            if exc.errno in (errno.EACCES, errno.EAGAIN):
                raise LockAcquisitionError(f"Could not acquire lock: {self.path}") from exc
            raise

    def release(self) -> None:
        if self.handle:
            fcntl.flock(self.handle, fcntl.LOCK_UN)
            self.handle.close()
            self.handle = None
            try:
                os.unlink(self.path)
            except OSError:
                pass

    def __enter__(self):
        self.acquire()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.release()
        return False
