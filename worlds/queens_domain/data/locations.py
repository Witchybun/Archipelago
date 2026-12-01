from dataclasses import dataclass
from typing import Optional, Dict, List

from worlds.queens_domain.strings.items import EventItem, ItemType, MainWeapon, Throwable, KeyItem, DuckFigurine, \
    Consumable, Money, Food
from worlds.queens_domain.strings.locations import NeasiedLocation, EventLocation
from worlds.queens_domain.strings.regions_entrances import NeasiedRegion, VerdantHollowRegion, PetrifiedGardenRegion, \
    DeimpoMausoleumRegion


@dataclass(frozen=True)
class QueensDomainLocation:
    location_id: Optional[int]
    name: str
    region: str
    original_item: str
    item_type: str


all_locations = []


# Some locations vary on multiple regions, so we default to Hollow Basin first.
def create_location(location_id: Optional[int], name: str, region: str = NeasiedRegion.starting_soldier_camp, item_type: str = "", original_item: str = ""):
    location = QueensDomainLocation(location_id, name, region, original_item, item_type)
    if location_id is not None:
        all_locations.append(location)
    return location


# Uses a structure of BASE LOCATION + type offset + pseudo value.  The base location ID will eventually be deprecated in favor of starting at 1.
# Should only put core, base locations here.  Setting oriented ones can be put in other lists.
# Idea is to give each location a name, a region, but also the type of item is there and the name of the original.
# If the item is not randomized, the system will still add the location, but as an event, in the case that the item is still logically necessary.
neasied_start = 0
isle_of_neasied_locations = [
    create_location(neasied_start + 1, NeasiedLocation.soldier_gift, NeasiedRegion.starting_soldier_camp, ItemType.main_weapon, original_item=MainWeapon.rusted_short_sword),
    create_location(neasied_start + 2, NeasiedLocation.dagger_belt, NeasiedRegion.main_lower_area, ItemType.mandatory, original_item=KeyItem.dagger_belt),
    create_location(neasied_start + 3, NeasiedLocation.throwing_dagger, NeasiedRegion.main_lower_area, ItemType.mandatory, original_item=Throwable.dagger),
    create_location(neasied_start + 4, NeasiedLocation.endu_key, NeasiedRegion.early_tomb, ItemType.mandatory, original_item=KeyItem.endu_shrine_key),
    create_location(neasied_start + 5, NeasiedLocation.stone_duck, NeasiedRegion.endu_sanctuary, ItemType.duck, original_item=DuckFigurine.stone),
    create_location(neasied_start + 6, NeasiedLocation.holy_sword_endu, NeasiedRegion.endu_sanctuary, ItemType.mandatory, original_item=MainWeapon.holy_sword_endu),
    create_location(neasied_start + 7, NeasiedLocation.dried_herbs_start_1, NeasiedRegion.starting_soldier_camp, ItemType.consumable, original_item=Consumable.dried_herb),
    create_location(neasied_start + 8, NeasiedLocation.elixir_start_1, NeasiedRegion.starting_soldier_camp, ItemType.consumable, original_item=Consumable.elixir),
    create_location(neasied_start + 9, NeasiedLocation.elixir_start_2, NeasiedRegion.starting_soldier_camp, ItemType.consumable, original_item=Consumable.elixir),
    create_location(neasied_start + 10, NeasiedLocation.elixir_start_3, NeasiedRegion.starting_soldier_camp, ItemType.consumable, original_item=Consumable.elixir),
    create_location(neasied_start + 11, NeasiedLocation.dried_herbs_start_2, NeasiedRegion.starting_soldier_camp, ItemType.consumable, original_item=Consumable.dried_herb),
    create_location(neasied_start + 12, NeasiedLocation.ancient_coin_lower_1, NeasiedRegion.main_lower_area, ItemType.money, original_item=Money.ancient_coins),
    create_location(neasied_start + 13, NeasiedLocation.ancient_coin_lower_2, NeasiedRegion.main_lower_area, ItemType.money, original_item=Money.ancient_coins),
    create_location(neasied_start + 14, NeasiedLocation.grilled_fish_lower_1, NeasiedRegion.main_lower_area, ItemType.food, original_item=Food.grilled_fish),
    create_location(neasied_start + 15, NeasiedLocation.meal_ticket_lower_1, NeasiedRegion.main_lower_area, ItemType.meal_ticket, original_item=Food.meal_ticket),
    create_location(neasied_start + 16, NeasiedLocation.ancient_coin_lower_3, NeasiedRegion.main_lower_area, ItemType.money, original_item=Money.ancient_coins),

    create_location(neasied_start + 17, NeasiedLocation.rusted_spear, NeasiedRegion.main_lower_area, ItemType.main_weapon, original_item=MainWeapon.rusted_spear),
    create_location(neasied_start + 18, NeasiedLocation.ancient_coin_lower_4, NeasiedRegion.main_lower_area, ItemType.money, original_item=Money.ancient_coins),
    create_location(neasied_start + 19, NeasiedLocation.roasted_ojum_lower_1, NeasiedRegion.main_lower_area, ItemType.consumable, original_item=Consumable.roasted_ojum),
    create_location(neasied_start + 20, NeasiedLocation.dried_herbs_lower_1, NeasiedRegion.main_lower_area, ItemType.consumable, original_item=Consumable.dried_herb),
    create_location(neasied_start + 21, NeasiedLocation.dried_herbs_lower_2, NeasiedRegion.main_lower_area, ItemType.consumable, original_item=Consumable.dried_herb),
    create_location(neasied_start + 22, NeasiedLocation.ancient_coin_lower_5, NeasiedRegion.main_lower_area, ItemType.money, original_item=Money.ancient_coins),
    create_location(neasied_start + 23, NeasiedLocation.elixir_lower_1, NeasiedRegion.main_lower_area, ItemType.consumable, original_item=Consumable.elixir),
    create_location(neasied_start + 24, NeasiedLocation.ancient_coin_lower_6, NeasiedRegion.main_lower_area, ItemType.money, original_item=Money.ancient_coins),
    create_location(neasied_start + 25, NeasiedLocation.dried_herbs_lower_3, NeasiedRegion.main_lower_area, ItemType.consumable, original_item=Consumable.dried_herb),
    create_location(neasied_start + 26, NeasiedLocation.dried_herbs_lower_4, NeasiedRegion.main_lower_area, ItemType.consumable, original_item=Consumable.dried_herb),
    create_location(neasied_start + 27, NeasiedLocation.ancient_coin_lower_7, NeasiedRegion.main_lower_area, ItemType.money, original_item=Money.ancient_coins),
    create_location(neasied_start + 28, NeasiedLocation.wind_gem, NeasiedRegion.middle_graveyard, ItemType.mandatory, original_item=MainWeapon.holy_sword_endu),
    create_location(neasied_start + 29, NeasiedLocation.azure_torch, NeasiedRegion.path_to_tower, ItemType.mandatory, original_item=MainWeapon.azure_torch),
]

# Reasonable way of defining events.  Can use a generic method to add them all.
# Sometimes a region can have multiple events so defining by region is probably faster than constant lookups.
# Since it uses the create_location method but doesn't need item type or region info as a duplicate, its easily omitted.
event_locations: Dict[str, List[QueensDomainLocation]] = {
    NeasiedRegion.wing_altar: [
        create_location(None, EventLocation.neasied_wing_gate_switch, original_item=EventItem.neasied_wing_gate_switch)
    ],
    NeasiedRegion.central_blue_flame_tower: [
        create_location(None, EventLocation.central_tower_lit, original_item=EventItem.blue_flame),
        create_location(None, EventLocation.central_tower_elevator, original_item=EventItem.central_tower_elevator),
    ],
    NeasiedRegion.graveyard_blue_flame_tower: [
        create_location(None, EventLocation.graveyard_tower_lit, original_item=EventItem.blue_flame),
    ],
    DeimpoMausoleumRegion.lobby_lower: [
        create_location(None, EventLocation.mausoleum_lobby_switch, original_item=EventItem.mausoleum_lobby_switch)
    ],
    VerdantHollowRegion.main_lower: [
      create_location(None, EventLocation.verdant_altar, original_item=EventItem.verdant_altar)
    ],
}