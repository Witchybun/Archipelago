import logging
from random import Random
from typing import Protocol, Union, Dict, List

from BaseClasses import ItemClassification, Item
from worlds.queens_domain.data.items import all_items, QueensDomainItemData, all_filler_items

logger = logging.getLogger(__name__)


# I use a method call technique Jouramie used in Stardew Valley, so you can also study how they do this sort of thing.
class QueensDomainItemFactory(Protocol):
    def __call__(self, name: Union[str, QueensDomainItemData], override_classification: ItemClassification = None) -> Item:
        raise NotImplementedError

item_table = all_items.copy()
complete_items_by_name = {item.name: item for item in item_table}

# Currently this just adds only the actual items randomized.
def create_items(item_factory: QueensDomainItemFactory, item_list: List[str], excluded_items: List[Item], random: Random) -> List[Item]:
    items: List[Item] = []
    list_copy = item_list.copy()
    excluded_count = 0
    for excluded_item in excluded_items:
        if excluded_item.name in list_copy:
            list_copy.remove(excluded_item.name)
            excluded_count += 1
    for item in item_list:
        items.append(item_factory(item))
    create_filler(item_factory, items, excluded_count, random)
    return items

# If you start inventory and remove from the item pool, replace with filler.
def create_filler (item_factory: QueensDomainItemFactory, items: List[Item], filler_count: int, random: Random) -> List[Item]:
    for _ in range(filler_count):
        random_filler = random.choice(all_filler_items)
        items.append(item_factory(random_filler))
    return items
