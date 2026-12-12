# Working on the apworld

`rustlegacy/` is the Archipelago world. What the game does with it is the `Archipelago` plugin, in
[rustlegacy-plugins](https://github.com/rustlegacyio/rustlegacy-plugins). The game decides nothing: prices, conditions, gates
and income all come from `fill_slot_data`.

Clone Archipelago in `.ap`, link `rustlegacy` as `.ap/worlds/rustlegacy`, and install its requirements (kivy aside) and pytest
in a Python 3.13 environment in `.venv`.

- Tests, from `.ap`: `AP_TEST_WORLDS=rustlegacy python -m pytest worlds/rustlegacy test/general`
- 1000 random seeds: `python tools/fuzz.py`
- Build, from `.ap`: `python Launcher.py "Build APWorlds" -- "Rust Legacy"`, then `build/apworlds/rustlegacy.apworld`
- `rustlegacy/data/recipes.json` comes from the game and is not edited by hand. After any change to what `fill_slot_data`
  returns, run `python tools/example.py`.
