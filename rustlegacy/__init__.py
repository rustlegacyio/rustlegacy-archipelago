"""Archipelago world of Rust Legacy, the s&box game."""
from typing import Any

from BaseClasses import CollectionState, Location, Region, Tutorial
from worlds.AutoWorld import WebWorld, World

from . import items, shop
from .options import RustLegacyOptions


class RustLegacyWeb(WebWorld):
    theme = "dirt"
    rich_text_options_doc = False
    tutorials = [Tutorial("Setup Guide", "How to play Rust Legacy in a multiworld.", "English", "setup_en.md", "setup/en",
                          ["RedFive"])]


class RustLegacyLocation(Location):
    game = "Rust Legacy"


class RustLegacyWorld(World):
    """
    Rust Legacy is a survival game on s&box: gather, build, and stay alive on an island with zombies and armed bots. Your
    recipes are scattered across the multiworld; buy your way along the four paths of the shop to send the others theirs,
    and craft the charges that blow the sealed vault open.
    """

    game = "Rust Legacy"
    web = RustLegacyWeb()
    options_dataclass = RustLegacyOptions
    options: RustLegacyOptions
    item_name_to_id = items.ITEM_NAME_TO_ID
    location_name_to_id = shop.LOCATION_NAME_TO_ID
    item_name_groups = {"Recipes": set(items.POOL), "Packs": set(items.PACKS), "Vault": set(shop.VAULT)}
    location_name_groups = {path: {name for name in shop.LOCATION_NAME_TO_ID if name.startswith(f"{path} ")}
                            for path in shop.PATHS}
    origin_region_name = "Segment 1"
    ut_can_gen_without_yaml = True

    @staticmethod
    def interpret_slot_data(slot_data: dict[str, Any]) -> dict[str, Any]:
        """Universal Tracker generates the world again with what this returns."""
        return slot_data

    def generate_early(self) -> None:
        tracked = getattr(self.multiworld, "re_gen_passthrough", {}).get(self.game)
        if tracked:
            self.paths = tracked["paths"]
            return
        self.paths = shop.make_paths(self.random, self.options.slots_per_path.value, self.options.max_price.value,
                                     self.options.expected_players.value)

    def create_regions(self) -> None:
        # one region per quarter, each behind the one before: a path is bought in order
        before = None
        for quarter, gate in enumerate(shop.GATES, 1):
            region = Region(f"Segment {quarter}", self.player, self.multiworld)
            self.multiworld.regions.append(region)
            for path in self.paths:
                for slot in path["slots"]:
                    if slot["segment"] == quarter:
                        name = self.location_id_to_name[slot["id"]]
                        region.locations.append(RustLegacyLocation(self.player, name, slot["id"], region))
            if before is not None:
                before.connect(region, rule=self.opens(gate))
            before = region

    def opens(self, gate: list[list[str]]):
        def rule(state: CollectionState) -> bool:
            return shop.is_open(gate, lambda name: state.has(name, self.player))
        return rule

    def create_item(self, name: str) -> items.RustLegacyItem:
        return items.RustLegacyItem(name, items.classification(name), self.item_name_to_id[name], self.player)

    def get_filler_item_name(self) -> str:
        return self.random.choices(list(items.PACKS), [pack[3] for pack in items.PACKS.values()])[0]

    def create_items(self) -> None:
        pool = [self.create_item(name) for name in items.POOL]
        free = len(self.multiworld.get_unfilled_locations(self.player)) - len(pool)
        self.multiworld.itempool += pool + [self.create_filler() for _ in range(free)]

    def set_rules(self) -> None:
        self.multiworld.completion_condition[self.player] = lambda state: state.has_all(shop.VAULT, self.player)

    def fill_slot_data(self) -> dict[str, Any]:
        return {
            "format": 1,
            "recipes": {str(code): name for name, code in items.POOL.items()},
            "locked": items.LOCKED,
            "grants": items.grants(self.options.pack_size.value),
            "gates": shop.GATES,
            "paths": self.paths,
            "income": shop.INCOME,
            "goals": ["vault"],
            "goal_mode": "any",
            "vault_charges": self.options.vault_charges.value,
            "vault_needs": shop.VAULT,
        }
