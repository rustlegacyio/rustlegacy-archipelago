from dataclasses import dataclass

from Options import PerGameCommonOptions, Range, StartInventoryPool


class ExpectedPlayers(Range):
    """How many people will play this world together. Prices and the amounts asked for follow it: two players is the
    reference, one player pays half."""

    display_name = "Expected Players"
    range_start = 1
    range_end = 10
    default = 2


class SlotsPerPath(Range):
    """How many slots each of the four shop paths has. Four times as many checks: 80 by default."""

    display_name = "Slots per Path"
    range_start = 16
    range_end = 30
    default = 20


class MaxPrice(Range):
    """Price in dollars of the last slot of each path, for two players. The first one costs 50."""

    display_name = "Highest Price"
    range_start = 200
    range_end = 5000
    default = 800


class PackSize(Range):
    """Size of the resource packs and of the bundles of dollars, in percent."""

    display_name = "Pack Size"
    range_start = 25
    range_end = 400
    default = 100


class VaultCharges(Range):
    """How many Explosive Charges it takes to blow the sealed vault open, which wins the game. One charge is about 700 sulfur."""

    display_name = "Vault Charges"
    range_start = 1
    range_end = 50
    default = 20


@dataclass
class RustLegacyOptions(PerGameCommonOptions):
    expected_players: ExpectedPlayers
    slots_per_path: SlotsPerPath
    max_price: MaxPrice
    pack_size: PackSize
    vault_charges: VaultCharges
    start_inventory_from_pool: StartInventoryPool
