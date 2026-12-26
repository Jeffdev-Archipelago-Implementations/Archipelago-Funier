from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle

class ExtraStartingChest(Toggle):
    """
    Adds an extra chest in the bottom left, making room for an extra Confetti Cannon.
    """

    display_name = "Extra Starting Chest"


class TrapChance(Range):
    """
    Percentage chance that any given Confetti Cannon will be replaced by a Math Trap.
    """

    display_name = "Trap Chance"

    range_start = 0
    range_end = 100
    default = 0


@dataclass
class FuniRaccoonOptions(PerGameCommonOptions):
    extra_starting_chest: ExtraStartingChest
    trap_chance: TrapChance


option_groups = [
    OptionGroup(
        "Gameplay Options",
        [ExtraStartingChest, TrapChance],
    ),
]
