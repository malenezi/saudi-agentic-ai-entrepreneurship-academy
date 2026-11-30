# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""One writer per state folder.

The agent's state (conversations, approvals, counters) and its audit chain are read at start and extended
as it works. Two processes doing that at once would hand out the same approval number twice and fork the
hash chain. This lock makes the second process wait for the first, then give up with a clear message.

A lock file created with O_EXCL, which behaves the same on Linux, macOS and Windows. It is cooperative: it
protects against two copies of this program, not against someone editing the files by hand.
"""
import os
import time


class StateBusy(RuntimeError):
    pass


class StateLock:
    def __init__(self, folder, wait_seconds=15.0):
        self.path = os.path.join(folder, "state.lock")
        self.wait_seconds = wait_seconds
        self.held = False

    def _owner_gone(self):
        """True only where we can tell safely that the process that wrote the lock no longer exists."""
        if os.name == "nt":                     # os.kill(pid, 0) is not a harmless probe on Windows
            return False
        try:
            with open(self.path, encoding="utf-8") as f:
                pid = int(f.read().strip() or 0)
        except (OSError, ValueError):
            return False
        if pid <= 0:
            return False
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return True
        except OSError:
            return False
        return False

    def acquire(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        deadline = time.monotonic() + self.wait_seconds
        while True:
            try:
                fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
                os.write(fd, str(os.getpid()).encode("ascii"))
                os.close(fd)
                self.held = True
                return self
            except FileExistsError:
                if self._owner_gone():
                    try:
                        os.remove(self.path)
                    except OSError:
                        pass
                    continue
                if time.monotonic() >= deadline:
                    raise StateBusy("another process is using this state folder (%s). If none is running, delete "
                                    "that file." % self.path)
                time.sleep(0.05)

    def release(self):
        if self.held:
            self.held = False
            try:
                os.remove(self.path)
            except OSError:
                pass
