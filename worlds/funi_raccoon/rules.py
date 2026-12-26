from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule

from .options import HardMode

if TYPE_CHECKING:
    from .world import FuniRaccoonWorld

HAS_KEY = Has("Key") 


def set_all_rules(world: FuniRaccoonWorld) -> None:

    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)


def set_all_entrance_rules(world: FuniRaccoonWorld) -> None:
    overworld_to_bottom_right_room = world.get_entrance("Overworld to Bottom Right Room")
    overworld_to_top_left_room = world.get_entrance("Overworld to Top Left Room")
    right_room_to_final_boss_room = world.get_entrance("Right Room to Final Boss Room")

    can_destroy_bush = Has("Sword")

    world.set_rule(overworld_to_bottom_right_room, can_destroy_bush)
    
    button_pressed = Has("Top Left Room Button Pressed")
    world.set_rule(right_room_to_final_boss_room, button_pressed)

    if world.options.hammer:
        overworld_to_top_middle_room = world.get_entrance("Overworld to Top Middle Room")
        can_smash_brick = Has("Hammer")
        world.set_rule(overworld_to_top_middle_room, can_smash_brick)

    world.set_rule(overworld_to_top_left_room, HAS_KEY)

def set_all_location_rules(world: FuniRaccoonWorld) -> None:
    can_defeat_basic_enemy: Rule = Has("Sword")

    if world.options.hard_mode:
        can_withstand_a_hit = Has("Shield") | Has("Health Upgrade")
        can_defeat_basic_enemy = can_defeat_basic_enemy & can_withstand_a_hit

    right_room_enemy = world.get_location("Right Room Enemy Drop")
    world.set_rule(right_room_enemy, can_defeat_basic_enemy)

    has_sword_and_shield: Rule = HasAll("Sword", "Shield")

    has_both_health_upgrades = Has("Health Upgrade", count=2)

    hard_mode_is_off = OptionFilter(HardMode, False)

    can_defeat_final_boss = has_sword_and_shield & (hard_mode_is_off | has_both_health_upgrades)

    final_boss = world.get_location("Final Boss Defeated")
    world.set_rule(final_boss, can_defeat_final_boss)


def set_completion_condition(world: FuniRaccoonWorld) -> None:
    world.set_completion_rule(Has("Victory"))
