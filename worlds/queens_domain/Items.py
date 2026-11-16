import logging
from random import Random
from typing import Protocol, Union, Dict, List

from BaseClasses import ItemClassification, Item
from worlds.queens_domain import QueensDomainOptions
from worlds.queens_domain.data.items import all_items, QueensDomainItemData, held_base_weapons

logger = logging.getLogger(__name__)


# I use a method call technique Jouramie used in Stardew Valley, so you can also study how they do this sort of thing.
class QueensDomainItemFactory(Protocol):
    def __call__(self, name: Union[str, QueensDomainItemData], override_classification: ItemClassification = None) -> Item:
        raise NotImplementedError

item_table = all_items.copy()
complete_items_by_name = {item.name: item for item in item_table}

def create_items(item_factory: QueensDomainItemFactory, locations_count: int, items_to_exclude: List[Item],
                 ut_starting_weapon: str, options: QueensDomainOptions,
                 random: Random) -> (List[Item], List[Item], Item):
    items: List[Item] = []
    queens_domain_items = create_queens_domain_items(item_factory,  options)
    for item in items_to_exclude:
        if item in queens_domain_items:
            queens_domain_items.remove(item)
    assert len(
        queens_domain_items) <= locations_count, (f"There should be at least as many locations [{locations_count}] "
                                            f"as there are mandatory items [{len(queens_domain_items)}]")
    items += queens_domain_items
    if ut_starting_weapon != "":
        chosen_weapon = ut_starting_weapon
    else:
        chosen_weapon = determine_starting_weapon(random, options)
    starting_weapon_choice = item_factory(chosen_weapon)
    for item in items:
        if item.name == starting_weapon_choice.name:
            items.remove(item)
            break
    logger.debug(f"Created {len(queens_domain_items)} unique items")
    filler_slots = locations_count - len(items)
    _, local_filler = create_filler(item_factory, options, random, filler_slots, items)

    return items, local_filler, starting_weapon_choice


def determine_starting_weapon(random: Random, options: QueensDomainOptions):
    # Good idea to write up code to pick a random weapon from the game.
    # I would pick something you could get like, around early Neasied, maybe Obmuer can also be included a bit.
    # Options can make it so if other weapons are included due to settings you can pick those also.
    return held_base_weapons[0]


def create_queens_domain_items(item_factory: QueensDomainItemFactory, options: QueensDomainOptions) -> List[Item]:
    items = []
    return items

def create_filler (item_factory: QueensDomainItemFactory, options: QueensDomainOptions, random: Random, filler_slots: int, items: List[Item]):
    return items
