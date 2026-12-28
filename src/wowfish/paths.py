"""Persistent user data for the portable educational build.

Frozen executables keep data beside the actual executable, not its temporary
PyInstaller extraction directory or the current working directory.
STARDEW_HELPER_HOME (or the legacy WOWFISH_HOME) overrides the location for tests.
Source installs continue to use the operating system's standard directories.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import platformdirs

APP_NAME = "Stardew Helper"


def _home() -> Path | None:
    raw = os.environ.get("STARDEW_HELPER_HOME") or os.environ.get("WOWFISH_HOME")
    if raw:
        return Path(raw).expanduser()
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent / "Data"
    return None


def _ensure(p: Path) -> Path:
    p.mkdir(parents=True, exist_ok=True)
    return p


def config_dir() -> Path:
    home = _home()
    return _ensure(home / "config" if home else Path(platformdirs.user_config_dir(APP_NAME)))


def cache_dir() -> Path:
    home = _home()
    return _ensure(home / "cache" if home else Path(platformdirs.user_cache_dir(APP_NAME)))


def log_dir() -> Path:
    home = _home()
    return _ensure(home / "log" if home else Path(platformdirs.user_log_dir(APP_NAME)))


def config_file() -> Path:
    return config_dir() / "config.toml"


def log_file() -> Path:
    return log_dir() / "Stardew-Helper.log"
