# utilkit

Shared helper functions for text, files and dates, packaged once so teams stop copying scripts.

## Install

Python 3.11 or newer is required.

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -e ".[dev]"

`pip install -e .` alone installs the library without pytest.

## Use

    import utilkit

    utilkit.slugify("Hello, World!")
    utilkit.human_size(1536)
    utilkit.days_between(
        utilkit.parse_date("2026-01-01"), utilkit.parse_date("2026-01-31")
    )

Command line:

    utilkit --version
    utilkit slugify "Hello, World!"
    utilkit words "one two three"
    utilkit days-between 2026-01-01 2026-01-31

The same commands work as `python -m utilkit ...`.

## Public API

| Module | Functions |
|--------|-----------|
| `utilkit.text` | `slugify`, `truncate`, `word_count` |
| `utilkit.files` | `ensure_dir`, `read_lines`, `safe_filename`, `human_size` |
| `utilkit.dates` | `parse_date`, `days_between`, `is_weekend`, `add_business_days` |

Everything listed in `utilkit.__all__` is public and importable straight from `utilkit`.

## Test

    pytest

The tests import the installed package, never file paths. They work from any directory:

    cd /tmp
    pytest /path/to/utilkit-repo/tests

## Design notes

- Imports between modules are absolute (`from utilkit.text import slugify`). The dependency order is one way: `text` and `dates` import nothing from the package, `files` imports `text`, `cli` imports the others, and `__init__` never imports `cli`. This keeps circular imports impossible. A test imports each module alone to prove it.
- Standard library name clashes are avoided on purpose. Modules are named `text`, `files` and `dates`, not `string`, `types`, `email` or `datetime`. Because imports are absolute and the package is installed, `dates.py` can safely use the standard `datetime` module.
- Only `utilkit*` is packaged (`[tool.setuptools.packages.find]`), so `tests/` is not shipped.
- The version lives in one place, `utilkit.__version__`, and `pyproject.toml` reads it dynamically.

## Stretch: TestPyPI

    pip install build twine
    python -m build
    twine upload --repository testpypi dist/*
    pip install --index-url https://test.pypi.org/simple/ utilkit
