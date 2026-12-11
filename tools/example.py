"""Writes slot_data.example.json, the default slot_data of seed 1: the tests here and those of the game read the same one.

    .venv/Scripts/python tools/example.py [a second folder to write it to]
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".ap"))
os.environ.setdefault("AP_TEST_WORLDS", "rustlegacy")

import test  # noqa: E402, F401 (turns the dependency updater off)
from test.general import setup_solo_multiworld  # noqa: E402
from worlds.rustlegacy import RustLegacyWorld  # noqa: E402

world = setup_solo_multiworld(RustLegacyWorld, seed=1).worlds[1]
text = json.dumps(world.fill_slot_data(), indent=1) + "\n"
for folder in [ROOT / "rustlegacy/test", *map(Path, sys.argv[1:])]:
    (folder / "slot_data.example.json").write_text(text, encoding="utf-8", newline="\n")
