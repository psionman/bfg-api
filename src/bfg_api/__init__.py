"""Initialise the application."""

from importlib.metadata import metadata, version

# must be package name in pyproject.toml
__app_name__ = "bfg-api"

meta = metadata(__app_name__)
__summary__: str = meta["Summary"]
__author__: str = meta["Author"]
__version__: str = version(__app_name__)
