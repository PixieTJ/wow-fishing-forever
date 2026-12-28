"""Portable data paths work independently of the current working directory."""

import sys
from dataclasses import replace

from wowfish import paths
from wowfish.config import load_config, save_config


def test_frozen_data_is_beside_executable(tmp_path, monkeypatch):
    monkeypatch.delenv("WOWFISH_HOME", raising=False)
    monkeypatch.delenv("STARDEW_HELPER_HOME", raising=False)
    folder = tmp_path / "Portable App"
    folder.mkdir()
    executable = folder / "Stardew Helper.exe"
    executable.touch()
    elsewhere = tmp_path / "different-working-directory"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "executable", str(executable))
    monkeypatch.setattr(sys, "_MEIPASS", str(tmp_path / "temporary-extraction"), raising=False)
    data = folder / "Data"
    assert paths.config_file() == data / "config" / "config.toml"
    assert paths.cache_dir() == data / "cache"
    assert paths.log_file() == data / "log" / "Stardew-Helper.log"
    cfg, _ = load_config()
    cfg = replace(cfg, game=replace(cfg.game, cast_key="7"))
    save_config(cfg)
    assert load_config()[0].game.cast_key == "7"
    assert not (elsewhere / "Data").exists()
    assert not (tmp_path / "temporary-extraction" / "Data").exists()

    moved = tmp_path / "Moved App"
    folder.rename(moved)
    monkeypatch.setattr(sys, "executable", str(moved / executable.name))
    assert paths.config_file() == moved / "Data" / "config" / "config.toml"
    assert load_config()[0].game.cast_key == "7"


def test_explicit_home_overrides_portable_default(tmp_path, monkeypatch):
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "executable", str(tmp_path / "App.exe"))
    monkeypatch.setenv("WOWFISH_HOME", str(tmp_path / "legacy"))
    monkeypatch.delenv("STARDEW_HELPER_HOME", raising=False)
    assert paths.config_dir() == tmp_path / "legacy" / "config"
    monkeypatch.setenv("STARDEW_HELPER_HOME", str(tmp_path / "modern"))
    assert paths.config_dir() == tmp_path / "modern" / "config"
    assert not (tmp_path / "Data").exists()
