import re
import unicodedata


def slugify(value: str, separator: str = "-") -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_only = normalized.encode("ascii", "ignore").decode("ascii")
    cleaned = re.sub(r"[^a-zA-Z0-9]+", lambda _: separator, ascii_only)
    return cleaned.strip(separator).lower()


def truncate(value: str, length: int, suffix: str = "...") -> str:
    if length < len(suffix):
        raise ValueError("length must be at least the length of the suffix")
    if len(value) <= length:
        return value
    return value[: length - len(suffix)] + suffix


def word_count(value: str) -> int:
    return len(value.split())
