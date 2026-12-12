import json
from pathlib import Path
from unittest.mock import patch

from BaseClasses import ItemClassification, MultiWorld
from test.bases import WorldTestBase

from ..items import RECIPES
from ..shop import GATES, PATHS, VAULT, conditions

START = {r["title"] for r in RECIPES if r["pool"] == "start"}


class RustLegacyTestBase(WorldTestBase):
    game = "Rust Legacy"

    def slot_data(self):
        return self.world.fill_slot_data()

    def reach(self, segment):
        """Every slot of that segment, on the four paths; they must agree."""
        ids = {s["id"] for p in self.slot_data()["paths"] for s in p["slots"] if s["segment"] == segment}
        answers = {self.can_reach_location(self.world.location_id_to_name[i]) for i in ids}
        self.assertEqual(len(answers), 1)
        return answers.pop()


class TestDefault(RustLegacyTestBase):
    def test_counts(self):
        self.assertEqual(len([loc for loc in self.multiworld.get_locations(1) if loc.address]), 80)
        self.assertEqual(len(self.multiworld.itempool), 80)
        names = [i.name for i in self.multiworld.itempool]
        for r in RECIPES:
            self.assertEqual(names.count(r["title"]), 1 if r["pool"] in ("removed", "learned") else 0, r["title"])

    def test_gates(self):
        self.assertTrue(self.reach(1))
        self.assertFalse(self.reach(2))
        self.collect_by_name("Furnace")
        self.assertFalse(self.reach(2))
        self.collect_by_name("Hatchet")
        self.assertTrue(self.reach(2))
        self.assertFalse(self.reach(3))
        self.collect_by_name("Workbench")
        self.assertFalse(self.reach(3))
        self.collect_by_name("Low Quality Metal")
        self.assertTrue(self.reach(3))
        self.collect_by_name(["Revolver", "9mm Ammo"])
        self.assertFalse(self.reach(4), "no gunpowder")
        self.collect_by_name("Gunpowder")
        self.assertTrue(self.reach(4))

    def test_a_gun_needs_its_own_ammo(self):
        self.collect_by_name(["Furnace", "Hatchet", "Workbench", "Low Quality Metal", "Gunpowder", "Revolver", "556 Ammo"])
        self.assertFalse(self.reach(4))
        self.collect_by_name("M4")
        self.assertTrue(self.reach(4))

    def test_later_segments_need_the_earlier_ones(self):
        self.collect_by_name(["Workbench", "Low Quality Metal", "Gunpowder", "Revolver", "9mm Ammo"])
        self.assertFalse(self.reach(3))
        self.assertFalse(self.reach(4))

    def test_vault_needs(self):
        chain = ["Workbench", "Furnace", "Gunpowder", "Flare", "Explosives", "Explosive Charge"]
        self.assertEqual(sorted(VAULT), sorted(chain))
        for missing in chain:
            items = self.get_items_by_name([n for n in chain if n != missing])
            self.collect(items)
            self.assertBeatable(False)
            self.remove(items)
        self.collect_by_name(chain)
        self.assertBeatable(True)

    def test_vault_chain_is_complete(self):
        """Every ingredient down the chain is raw, smelted in the furnace, known at the start or in VAULT."""
        recipes = {r["title"]: r for r in RECIPES}
        smelted = {"Metal Fragments", "Sulfur"}
        todo, seen = ["Explosive Charge"], set()
        while todo:
            title = todo.pop()
            seen.add(title)
            self.assertTrue(title in VAULT or title in START, title)
            if recipes[title]["workbench"]:
                self.assertIn("Workbench", VAULT)
            for part in recipes[title]["ingredients"]:
                if part in smelted:
                    self.assertIn("Furnace", VAULT)
                elif part in recipes and part not in seen:
                    todo.append(part)

    def test_gates_are_progression(self):
        named = {n for gate in GATES for group in gate for alt in group for n in alt.split("+")} | set(VAULT)
        for name in named:
            self.assertTrue(self.world.create_item(name).classification & ItemClassification.progression, name)

    def test_slot_data_example(self):
        """The example the game's tests read (tools/archipelago/slot_data.example.json there) has today's shape."""
        example = json.loads((Path(__file__).parent / "slot_data.example.json").read_text(encoding="utf-8"))

        def shape(value):
            if isinstance(value, dict):
                return {k: shape(v) for k, v in value.items()} if "format" in value or "slots" in value or "id" in value or "payday" in value \
                    else [shape(next(iter(value.values())))] if value else []
            if isinstance(value, list):
                return [shape(value[0])] if value else []
            return "number" if isinstance(value, (int, float)) else type(value).__name__

        self.assertEqual(shape(json.loads(json.dumps(self.slot_data()))), shape(example))

    def test_slot_data_names_every_item(self):
        data = self.slot_data()
        ids = {str(i.code) for i in self.multiworld.itempool}
        self.assertFalse(ids - set(data["recipes"]) - set(data["grants"]))
        self.assertEqual(len(data["recipes"]), 61)
        self.assertEqual(len(data["locked"]), 85)
        self.assertFalse(START & set(data["locked"]))

    def test_prices(self):
        for path in self.slot_data()["paths"]:
            prices = [s["price"] for s in path["slots"]]
            self.assertEqual((prices[0], prices[-1]), (50, 800))
            self.assertEqual(prices, sorted(prices))


class TestConditions(RustLegacyTestBase):
    def test_conditions(self):
        for path in self.slot_data()["paths"]:
            last, highest = None, {}
            for slot in path["slots"]:
                key, amount = slot["key"], slot["amount"]
                self.assertNotEqual(key, last)
                self.assertGreaterEqual(amount, highest.get(key, 1))
                if key.startswith("build:"):
                    self.assertIn(key[6:], START)
                if key in ("kill:mutant", "open:airdrop"):
                    self.assertGreaterEqual(slot["segment"], 2)
                if key == "visit:radtown":
                    self.assertLessEqual(amount, 5)
                if key == "open:airdrop":  # one falls every 15 minutes, whoever is there
                    self.assertLessEqual(amount, 8)
                last, highest[key] = key, amount


class TestShort(TestConditions):
    options = {"slots_per_path": 16, "expected_players": 1}


class TestLong(TestConditions):
    options = {"slots_per_path": 30, "expected_players": 10, "pack_size": 400, "vault_charges": 50}

    def test_options_reach_the_game(self):
        data = self.slot_data()
        self.assertEqual([len(p["slots"]) for p in data["paths"]], [30] * 4)
        self.assertEqual(data["vault_charges"], 50)
        self.assertEqual(data["vault_needs"], VAULT)
        self.assertEqual(next(g for g in data["grants"].values() if g["name"] == "Wood Pack")["give"], {"Wood": 4000})


class TestPure(RustLegacyTestBase):
    auto_construct = False
    run_default_tests = False

    def test_paths_have_two_keys_in_segment_one(self):
        """Otherwise a path could not avoid the same condition twice in a row."""
        for path in PATHS:
            self.assertGreaterEqual(len(conditions(path, 1)), 2, path)


class TestUniversalTracker(WorldTestBase):
    """The tracker generates the world again from slot_data alone, without the YAML."""
    game = "Rust Legacy"
    auto_construct = False

    def test_same_logic_as_the_seed(self):
        self.options = {"slots_per_path": 27}
        self.world_setup()
        seed = self.world.fill_slot_data()
        self.options = {}
        with patch.object(MultiWorld, "re_gen_passthrough", {self.game: self.world.interpret_slot_data(seed)}, create=True):
            self.world_setup()
        self.assertTrue(self.world.ut_can_gen_without_yaml)
        self.assertEqual(self.world.fill_slot_data()["paths"], seed["paths"])
        for path in seed["paths"]:
            for slot in path["slots"]:
                location = self.multiworld.get_location(self.world.location_id_to_name[slot["id"]], 1)
                self.assertEqual(location.parent_region.name, f"Segment {slot['segment']}")


class TestGroups(RustLegacyTestBase):
    def test_hint_groups(self):
        self.assertIn("M4", self.world.item_name_groups["Recipes"])
        self.assertIn("Wood Pack", self.world.item_name_groups["Packs"])
        self.assertIn("Combat 3", self.world.location_name_groups["Combat"])
        self.assertEqual(len(self.world.item_name_groups["Vault"]), 6)


class TestStartWith(RustLegacyTestBase):
    """The page that writes the YAML lets people start with some recipes."""
    options = {"start_inventory_from_pool": {"Furnace": 1, "Hatchet": 1}}

    def test_it_is_an_option(self) -> None:
        self.assertEqual(dict(self.world.options.start_inventory_from_pool.value), {"Furnace": 1, "Hatchet": 1})
