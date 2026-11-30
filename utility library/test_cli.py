import subprocess
import sys

import pytest

from utilkit.cli import main


def test_slugify_command(capsys):
    assert main(["slugify", "Hello World"]) == 0
    assert capsys.readouterr().out.strip() == "hello-world"


def test_words_command(capsys):
    assert main(["words", "a b c"]) == 0
    assert capsys.readouterr().out.strip() == "3"


def test_days_between_command(capsys):
    assert main(["days-between", "2026-01-01", "2026-01-11"]) == 0
    assert capsys.readouterr().out.strip() == "10"


def test_days_between_bad_date(capsys):
    assert main(["days-between", "nope", "2026-01-11"]) == 2
    assert "error" in capsys.readouterr().err


def test_version_flag(capsys):
    with pytest.raises(SystemExit) as exit_info:
        main(["--version"])
    assert exit_info.value.code == 0
    assert "utilkit 0.1.0" in capsys.readouterr().out


def test_module_execution():
    result = subprocess.run(
        [sys.executable, "-m", "utilkit", "slugify", "Run As Module"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout.strip() == "run-as-module"
