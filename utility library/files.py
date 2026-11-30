from pathlib import Path

from utilkit.text import slugify

_UNITS = ("B", "KB", "MB", "GB", "TB")


def ensure_dir(path: str | Path) -> Path:
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def read_lines(path: str | Path) -> list[str]:
    return Path(path).read_text(encoding="utf-8").splitlines()


def safe_filename(name: str) -> str:
    parsed = Path(name)
    stem = slugify(parsed.stem) or "untitled"
    return f"{stem}{parsed.suffix.lower()}"


def human_size(num_bytes: int) -> str:
    if num_bytes < 0:
        raise ValueError("num_bytes must not be negative")
    size = float(num_bytes)
    for unit in _UNITS[:-1]:
        if size < 1024:
            return f"{int(size)} B" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} {_UNITS[-1]}"
