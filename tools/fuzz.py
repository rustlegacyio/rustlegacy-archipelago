"""Generates seeds with random options and checks that each can be won: half alone, half with two other games.

    .venv/Scripts/python tools/fuzz.py [1000]
"""
import os
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".ap"))
os.environ["AP_TEST_WORLDS"] = "rustlegacy,checksfinder,clique,yachtdice"

import test  # noqa: E402, F401 (turns the dependency updater off)
from Fill import distribute_items_restrictive  # noqa: E402
from Options import Range  # noqa: E402
from test.general import gen_steps, setup_multiworld  # noqa: E402
from worlds.AutoWorld import AutoWorldRegister, call_all  # noqa: E402

games = AutoWorldRegister.world_types
ours = games["Rust Legacy"]
count = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
failed = 0
for seed in range(count):
    rng = random.Random(seed)
    options = {name: rng.choice([o.range_start, o.range_end, rng.randint(o.range_start, o.range_end)])
               for name, o in ours.options_dataclass.type_hints.items()
               if issubclass(o, Range) and name != "progression_balancing"}
    options["accessibility"] = rng.choice(["full", "minimal"])
    worlds = [ours] if seed % 2 else [ours, games["ChecksFinder"], games["Yacht Dice"]]
    try:
        multiworld = setup_multiworld(worlds, gen_steps, seed, [options] + [{}] * (len(worlds) - 1))
        distribute_items_restrictive(multiworld)
        call_all(multiworld, "post_fill")
        assert not multiworld.get_unfilled_locations(), "empty slots"
        assert multiworld.can_beat_game(), "cannot be won"
    except Exception as error:
        failed += 1
        print(f"seed {seed} {options}: {type(error).__name__} {str(error)[:300]}")
print(f"{count - failed}/{count} seeds can be won")
sys.exit(failed > 0)
