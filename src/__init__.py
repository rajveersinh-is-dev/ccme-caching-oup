__doc__ = """CC-ME Caching Source Package.

This package provides the core functionality for the CC‑ME caching system.
It exposes package metadata such as the version string and defines the
public interface of the top‑level package.  Keeping this file minimal and
well‑typed ensures fast import times and a clear contract for downstream
code.
"""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

# ---------------------------------------------------------------------------
# Package metadata
# ---------------------------------------------------------------------------
try:
    __version__: str = version(__name__)  # Dynamically obtain the installed version
except PackageNotFoundError:  # pragma: no cover – during development the package may not be installed
    __version__ = "0.0.0"

# Define the symbols that are intended to be imported when using
# ``from ccme_caching_oup import *``.  At the moment we only expose the version
# identifier, but the list can be extended without breaking the public API.
__all__: list[str] = ["__version__"]
