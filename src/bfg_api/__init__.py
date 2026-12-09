"""Initialise the application."""

import tomllib
from importlib.metadata import metadata
from pathlib import Path

# must be package name in pyproject.toml
__app_name__ = "bfg-api"

meta = metadata(__app_name__)
__summary__: str = meta["Summary"]
__author__: str = meta["Author"]


def _get_version() -> str:
    """Read the version directly from pyproject.toml.

    Avoids depending on installed package metadata, which isn't
    reliably present since project has no [build-system] and is
    run in-place via PYTHONPATH rather than pip/uv installed.
    """
    pyproject_path = (
        Path(__file__).resolve().parent.parent.parent / "pyproject.toml"
    )
    try:
        with open(pyproject_path, "rb") as f:
            data = tomllib.load(f)
        return data["project"]["version"]
    except (FileNotFoundError, KeyError):
        return "unknown"


__version__ = _get_version()
