"""The four paths of the shop: what each slot costs, what it asks for, and which recipes open each quarter of a path. The game
reads all of it from slot_data and decides nothing itself."""
from fractions import Fraction
from math import ceil
from random import Random

# Quarter of the paths: every group is needed, any entry of a group will do, "A+B" needs both. Each recipe named here can be
# crafted with the recipes known at the start and the gates before it.
GATES: list[list[list[str]]] = [
    [],
    [["Furnace"], ["Hatchet"]],
    [["Workbench"], ["Low Quality Metal"]],
    [["Gunpowder"], ["HandCannon+Handmade Shell", "Pipe Shotgun+Handmade Shell", "Revolver+9mm Ammo", "9mm Pistol+9mm Ammo",
                     "P250+9mm Ammo", "MP5A4+9mm Ammo", "Shotgun+Shotgun Shells", "M4+556 Ammo", "Bolt Action Rifle+556 Ammo"]],
]

# every recipe down the chain of an Explosive Charge that is not known at the start
VAULT = ["Workbench", "Furnace", "Gunpowder", "Flare", "Explosives", "Explosive Charge"]

# path: {what the game counts: (how many more at each slot, first quarter it may appear in)}
PATHS: dict[str, dict[str, tuple[Fraction, int]]] = {
    "Gathering": {"gather:Wood": (Fraction(300), 1), "gather:Stones": (Fraction(120), 1), "gather:Metal Ore": (Fraction(60), 1),
                  "gather:Sulfur Ore": (Fraction(40), 1), "gather:Cloth": (Fraction(15), 1), "gather:Leather": (Fraction(8), 1)},
    "Combat": {"kill:animal": (Fraction(3, 2), 1), "kill:zombie": (Fraction(3, 2), 1), "kill:mutant": (Fraction(3, 4), 2)},
    "Building": {"build:Wood Foundation": (Fraction(1), 1), "build:Wood Pillar": (Fraction(2), 1),
                 "build:Wood Wall": (Fraction(3), 1), "build:Wood Storage Box": (Fraction(2, 5), 1)},
    "Exploration": {"open:crate": (Fraction(3), 1), "open:airdrop": (Fraction(1, 4), 2), "visit:radtown": (Fraction(1, 4), 1)},
}
RADTOWNS = 5
MAX_SLOTS = 30

INCOME = {"gather_per_100": 20, "animal": 30, "zombie": 40, "mutant": 60, "bot": 100, "payday": 150, "payday_minutes": 10,
          "locked_loot": 40}


def location_id(path: int, number: int) -> int:
    return 7_610_000 + path * 100 + number


LOCATION_NAME_TO_ID = {f"{name} {n}": location_id(p, n) for p, name in enumerate(PATHS) for n in range(1, MAX_SLOTS + 1)}


def names(gates: list[list[list[str]]]) -> set[str]:
    return {name for gate in gates for group in gate for entry in group for name in entry.split("+")}


def is_open(gate: list[list[str]], has) -> bool:
    """has(name): whether that recipe was received."""
    return all(any(all(has(name) for name in entry.split("+")) for entry in group) for group in gate)


def segment(number: int, count: int) -> int:
    return 1 + (number - 1) * len(GATES) // count


def conditions(path: str, quarter: int) -> list[str]:
    return [key for key, (_, first) in PATHS[path].items() if quarter >= first]


def amount(path: str, key: str, number: int, players: int) -> int:
    if key == "visit:radtown":  # the whole lobby visits it once: more players change nothing
        return min(RADTOWNS, ceil(PATHS[path][key][0] * number))
    if key == "open:airdrop":  # one falls every 15 minutes, for everyone
        return ceil(PATHS[path][key][0] * number)
    return max(1, ceil(PATHS[path][key][0] * number * players / 2))


def price(number: int, count: int, max_price: int, players: int) -> int:
    dollars = 50 * (max_price / 50) ** ((number - 1) / (count - 1)) * players / 2
    return 5 * round(dollars / 5)


def make_paths(random: Random, count: int, max_price: int, players: int) -> list[dict]:
    paths = []
    for p, path in enumerate(PATHS):
        slots, last = [], None
        for n in range(1, count + 1):
            quarter = segment(n, count)
            last = random.choice([key for key in conditions(path, quarter) if key != last])
            slots.append({"id": location_id(p, n), "segment": quarter, "price": price(n, count, max_price, players),
                          "key": last, "amount": amount(path, last, n, players)})
        paths.append({"name": path, "slots": slots})
    return paths
