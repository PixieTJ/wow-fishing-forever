# Stardew Helper: portable educational build

This is a study fork of rsamf/wow-fishing-forever, distributed under its original
MIT license. The existing detection logic, reference assets, and game-specific
workflow have not been adapted to Stardew Valley. This build is a reference for
learning about capture, signal detection, and automation.

## Portable data

Extract the executable to a writable folder. When launched, it maintains its
persistent data in Data beside the executable rather than in your user profile:

- Data/config/config.toml: preferences and key bindings (created when saved)
- Data/cache/: cache, when needed
- Data/log/Stardew-Helper.log: diagnostics

To migrate preferences from the previous build, close the application, copy the
old config.toml into Data/config/ next to the executable, then launch. Do not
overwrite a newer config accidentally. The previous configuration is not deleted
or automatically imported. Move the entire folder, including Data, to preserve
your preferences.

Source installations still use normal OS paths. For testing, STARDEW_HELPER_HOME
(or the legacy WOWFISH_HOME variable) explicitly overrides the directory.
PyInstaller's temporary extraction at runtime is independent of persistent data.
