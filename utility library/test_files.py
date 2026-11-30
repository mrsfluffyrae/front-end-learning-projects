import pytest

from utilkit import ensure_dir, human_size, read_lines, safe_filename


def test_ensure_dir_creates_nested(tmp_path):
    target = tmp_path / "a" / "b"
    assert ensure_dir(target) == target
    assert target.is_dir()
    assert ensure_dir(target) == target


def test_read_lines(tmp_path):
    sample = tmp_path / "sample.txt"
    sample.write_text("one\ntwo\n", encoding="utf-8")
    assert read_lines(sample) == ["one", "two"]


def test_safe_filename_uses_text_module():
    assert safe_filename("My Report.PDF") == "my-report.pdf"


def test_safe_filename_fallback():
    assert safe_filename("???.txt") == "untitled.txt"


@pytest.mark.parametrize(
    ("size", "expected"),
    [(0, "0 B"), (1023, "1023 B"), (1024, "1.0 KB"), (1536, "1.5 KB"),
     (1024**2, "1.0 MB"), (1024**5, "1024.0 TB")],
)
def test_human_size(size, expected):
    assert human_size(size) == expected


def test_human_size_negative():
    with pytest.raises(ValueError):
        human_size(-1)
