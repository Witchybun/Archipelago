from dataclasses import dataclass
from typing import List

from BaseClasses import ItemClassification
from worlds.queens_domain.strings.items import UsableItem, HeldWeapon, Throwable, KeyItem, Food


# Makes a class we can readily use later when making actual AP items
@dataclass(frozen=True)
class QueensDomainItemData:
    code: int
    name: str
    classification: ItemClassification

    def __repr__(self):
        return f"{self.code} {self.name} (Classification: {self.classification})"

# Pre-define every item in a list for reference.
all_items: List[QueensDomainItemData] = []

# Just defines the item with the above but also puts it in the given list.
def create_item(code: int, name: str, classification: ItemClassification):
    item = QueensDomainItemData(code, name, classification)
    all_items.append(item)

    return item

# Uses a structure of BASE ITEM + type offset + pseudo value.  The base item ID will eventually be deprecated in favor of starting at 1.
# Not bad to break these up for reference when building items etc

# Can make the starting numbers anything though this is just useful to shift the values around later if you need to make more room.
usable_item_start = 0
usable_items = [
    create_item(usable_item_start + 1, UsableItem.dried_herbs, ItemClassification.filler),
]

held_weapon_start = 50
held_base_weapons = [
    create_item(held_weapon_start + 1, HeldWeapon.holy_sword_endu, ItemClassification.progression),
    create_item(held_weapon_start + 2, HeldWeapon.pandora_blade, ItemClassification.useful),  # You can define these later as progression when making them.
]

held_evolved_weapons = [

]

held_store_weapons = [

]

throwing_weapon_start = 100
throwing_weapons = [
    create_item(throwing_weapon_start + 1, Throwable.dagger, ItemClassification.progression),
    create_item(throwing_weapon_start + 2, Throwable.chakram, ItemClassification.useful),
    create_item(throwing_weapon_start + 3, Throwable.strange_stone_block, ItemClassification.progression),
]

store_throwing_weapons = [

]

key_item_start = 150
key_items = [
    # IMO, don't make this an actual item, give the player it automatically when given an above throwable.  Its here if you still want that.
    # create_item(key_item_start + 1, KeyItem.dagger_belt, ItemClassification.progression),
    create_item(key_item_start + 2, KeyItem.endu_shrine_key, ItemClassification.progression),
]

food_start = 200
food_items = [
    create_item(food_start + 1, Food.broiled_meat, ItemClassification.useful),
]


# Helps down the line.
all_item_data_by_name = {item.name: item for item in all_items}
all_filler_items = [item.name for item in all_items if item.classification == ItemClassification.filler]

# In Lunacid I let players define weights for filler and traps.  Can do the same and this can just be the default values.
# I did Name: Weight as a dictionary.
default_filler_weights = {
}

default_trap_weights = {
}
