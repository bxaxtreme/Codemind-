from pathlib import Path
from .helpers import IGNORED_DIRS, is_secret_file

def iter_project_files(root: Path, max_files: int = 10000):
    count = 0
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(root)
        if any(part in IGNORED_DIRS for part in relative.parts):
            continue
        if is_secret_file(path):
            continue
        try:
            if path.is_symlink():
                continue
        except OSError:
            continue
        yield path
        count += 1
        if count >= max_files:
            break

def read_text_safe(path: Path, max_bytes: int = 200_000):
    try:
        data = path.read_bytes()
        if len(data) > max_bytes or b"\x00" in data:
            return None
        return data.decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return None
