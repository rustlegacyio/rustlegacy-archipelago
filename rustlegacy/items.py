import json
import pkgutil

from BaseClasses import Item, ItemClassification

from .shop import GATES, VAULT, names

# written by tools/archipelago_recipes.py of the game: an id never changes and is never reused
RECIPES = json.loads(pkgutil.get_data(__name__, "data/recipes.json").decode("utf-8"))["recipes"]
POOL = {r["title"]: r["id"] for r in RECIPES if r["pool"] in ("removed", "learned")}
# everything the game has to take back: the research kit and the parts stay out of reach too
LOCKED = [r["title"] for r in RECIPES if r["pool"] != "start"]

# name: (id, what the delivery holds, dollars, weight). Append only, like the recipes.
PACKS = {
    "Wood Pack": (7601001, {"Wood": 1000}, 0, 1),
    "Stone Pack": (7601002, {"Stones": 500}, 0, 1),
    "Metal Pack": (7601003, {"Metal Fragments": 250}, 0, 1),
    "Sulfur Pack": (7601004, {"Sulfur": 150}, 0, 1),
    "Cloth Pack": (7601005, {"Cloth": 60}, 0, 1),
    "Leather Pack": (7601006, {"Leather": 40}, 0, 1),
    "Food Pack": (7601007, {"Cooked Chicken Breast": 10}, 0, 1),
    "Medical Kit": (7601008, {"Bandage": 5, "Small Medkit": 2}, 0, 1),
    "Arrow Pack": (7601009, {"Arrow": 40}, 0, 1),
    "Bundle of Dollars": (7601010, {}, 300, 3),
}

ITEM_NAME_TO_ID = POOL | {name: pack[0] for name, pack in PACKS.items()}

PROGRESSION = names(GATES) | set(VAULT)
USEFUL = {"Pick Axe"} | {name for name in POOL if name.startswith(("Kevlar ", "Rad Suit "))}


class RustLegacyItem(Item):
    game = "Rust Legacy"


def classification(name: str) -> ItemClassification:
    if name in PROGRESSION:
        return ItemClassification.progression
    return ItemClassification.useful if name in USEFUL else ItemClassification.filler


def grants(pack_size: int) -> dict[str, dict]:
    def scaled(amount: int) -> int:
        return max(1, round(amount * pack_size / 100)) if amount else 0

    return {str(code): {"name": name, "give": {item: scaled(n) for item, n in give.items()}, "dollars": scaled(dollars)}
            for name, (code, give, dollars, _) in PACKS.items()}
