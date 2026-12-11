# Rust Legacy for Archipelago

The [Archipelago](https://archipelago.gg) world of Rust Legacy, the s&box game.

- What it changes in the game: [rustlegacy/docs/en_Rust Legacy.md](rustlegacy/docs/en_Rust%20Legacy.md)
- How to play: [rustlegacy/docs/setup_en.md](rustlegacy/docs/setup_en.md)

## Working on it

Clone Archipelago 0.6.8 in `.ap`, link `rustlegacy` as `.ap/worlds/rustlegacy`, and install its requirements (kivy aside) and
pytest in a Python 3.13 environment in `.venv`.

- Tests, from `.ap`: `AP_TEST_WORLDS=rustlegacy python -m pytest worlds/rustlegacy test/general`
- 1000 random seeds: `python tools/fuzz.py`
- `rustlegacy/data/recipes.json` comes from the game and is not edited by hand. After any change to what `fill_slot_data`
  returns, run `python tools/example.py`.
