from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Entrance, Region

if TYPE_CHECKING:
    from .world import FuniRaccoonWorld


def create_and_connect_regions(world: FuniRaccoonWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: FuniRaccoonWorld) -> None:
    overworld = Region("Overworld", world.player, world.multiworld)
    top_left_room = Region("Top Left Room", world.player, world.multiworld)
    bottom_right_room = Region("Bottom Right Room", world.player, world.multiworld)
    right_room = Region("Right Room", world.player, world.multiworld)
    final_boss_room = Region("Final Boss Room", world.player, world.multiworld)

    regions = [overworld, top_left_room, bottom_right_room, right_room, final_boss_room]
    world.multiworld.regions += regions


def connect_regions(world: FuniRaccoonWorld) -> None:
    overworld = world.get_region("Overworld")
    top_left_room = world.get_region("Top Left Room")
    bottom_right_room = world.get_region("Bottom Right Room")
    right_room = world.get_region("Right Room")
    final_boss_room = world.get_region("Final Boss Room")

    overworld_to_bottom_right_room = Entrance(world.player, "Overworld to Bottom Right Room", parent=overworld)
    overworld.exits.append(overworld_to_bottom_right_room)

    overworld_to_bottom_right_room.connect(bottom_right_room)

    overworld.connect(right_room, "Overworld to Right Room")
    right_room.connect(final_boss_room, "Right Room to Final Boss Room")

    overworld.connect(top_left_room, "Overworld to Top Left Room", lambda state: state.has("Key", world.player))
