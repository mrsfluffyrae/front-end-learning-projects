import importlib
import subprocess
import sys
from importlib.metadata import entry_points, version

import pytest

import utilkit

MODULES = ["utilkit.text", "utilkit.files", "utilkit.dates", "utilkit.cli"]


def test_installed_version_matches_attribute():
    assert version("utilkit") == utilkit.__version__


def test_console_script_is_declared():
    scripts = entry_points(group="console_scripts")
    assert any(
        script.name == "utilkit" and script.value == "utilkit.cli:main"
        for script in scripts
    )


def test_public_api_is_complete():
    for name in utilkit.__all__:
        assert hasattr(utilkit, name)


@pytest.mark.parametrize("module", MODULES)
def test_each_module_imports_alone(module):
    result = subprocess.run(
        [sys.executable, "-c", f"import {module}"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize("module", MODULES)
def test_modules_are_importable(module):
    assert importlib.import_module(module)
