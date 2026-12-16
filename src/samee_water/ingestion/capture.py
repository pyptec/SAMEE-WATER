"""Bounded private JSONL capture. Rotation deletes the oldest capture."""
import json
import logging
import os
from pathlib import Path
from typing import Protocol


class Sink(Protocol):
    def write(self, record: dict) -> None: ...


class JsonlSink:
    def __init__(self, path, max_bytes, backups):
        self.path = Path(path)
        self.max_bytes = max_bytes
        self.backups = backups
        if max_bytes <= 0 or backups <= 0:
            raise ValueError("invalid capture limits")
        self.path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)

    def write(self, record):
        data = (json.dumps(record, ensure_ascii=True, separators=(",", ":"), default=str) + "\n").encode("utf-8")
        if len(data) > self.max_bytes:
            raise OSError("capture record exceeds rotation limit")
        if self.path.exists() and self.path.stat().st_size + len(data) > self.max_bytes:
            for i in range(self.backups, 0, -1):
                src = self.path if i == 1 else Path(str(self.path) + f".{i-1}")
                dst = Path(str(self.path) + f".{i}")
                if src.exists():
                    if i == self.backups and dst.exists():
                        logging.getLogger(__name__).warning("Oldest capture removed by rotation")
                    os.replace(src, dst)
        fd = os.open(self.path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        with os.fdopen(fd, "ab") as f:
            f.write(data)
            f.flush()
