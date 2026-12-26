from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from .world import FuniRaccoonWorld

ITEM_NAME_TO_ID = {
    "Key": 1,
}

DEFAULT_ITEM_CLASSIFICATIONS = {
    "Key": ItemClassification.progression,
}


class FuniRaccoonItem(Item):
    game = "Funi Raccoon Game"


def get_random_filler_item_name(world: FuniRaccoonWorld) -> str:
    if world.random.randint(0, 99) < world.options.trap_chance:
        return "Math Trap"
    return "Confetti Cannon"


def create_item_with_correct_classification(world: FuniRaccoonWorld, name: str) -> FuniRaccoonItem:
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]

    if name == "Health Upgrade" and world.options.hard_mode:
        classification = ItemClassification.progression

    return FuniRaccoonItem(name, classification, ITEM_NAME_TO_ID[name], world.player)

def create_all_items(world: FuniRaccoonWorld) -> None:
    itempool: list[Item] = [
        world.create_item("Key"),
    ]

    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]
    
    world.multiworld.itempool += itempool
