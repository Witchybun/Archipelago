from dataclasses import dataclass
from typing import Optional, Dict, List

from worlds.queens_domain.strings.items import EventItem
from worlds.queens_domain.strings.locations import NeasiedLocation, EventLocation
from worlds.queens_domain.strings.regions_entrances import NeasiedRegion, VerdantHollowRegion, PetrifiedGardenRegion, \
    DeimpoMausoleumRegion


@dataclass(frozen=True)
class QueensDomainLocation:
    location_id: Optional[int]
    name: str
    region: str
    forced_off_item: str


all_locations = []


# Some locations vary on multiple regions, so we default to Hollow Basin first.
def create_location(location_id: Optional[int], name: str, region: str = NeasiedRegion.starting_soldier_camp, forced_item: str = ""):
    location = QueensDomainLocation(location_id, name, region, forced_item)
    if location_id is not None:
        all_locations.append(location)
    return location


# Uses a structure of BASE LOCATION + type offset + pseudo value.  The base location ID will eventually be deprecated in favor of starting at 1.
# Should only put core, base locations here.  Setting oriented ones can be put in other lists.
neasied_start = 0
isle_of_neasied_locations = [
    create_location(neasied_start + 1, NeasiedLocation.soldier_gift, NeasiedRegion.starting_soldier_camp),
    create_location(neasied_start + 2, NeasiedLocation.dagger_belt, NeasiedRegion.main_lower_area),
    create_location(neasied_start + 3, NeasiedLocation.endu_key, NeasiedRegion.early_tomb),
    create_location(neasied_start + 4, NeasiedLocation.stone_duck, NeasiedRegion.endu_sanctuary),
    create_location(neasied_start + 5, NeasiedLocation.holy_sword_endu, NeasiedRegion.endu_sanctuary),
]

# Can define setting-only locations and can just skip including them when not relevant to settings.
food_start = 500
food_locations = [

]

# Reasonable way of defining events.  Can use a generic method to add them all.
# Sometimes a region can have multiple events so defining by region is probably faster than constant lookups.
event_locations: Dict[str, List[QueensDomainLocation]] = {
    NeasiedRegion.wing_altar: [
        create_location(None, EventLocation.neasied_wing_gate_switch, "", EventItem.neasied_wing_gate_switch)
    ],
    DeimpoMausoleumRegion.lobby_lower: [
        create_location(None, EventLocation.mausoleum_lobby_switch, "", EventItem.mausoleum_lobby_switch)
    ],
    VerdantHollowRegion.main_lower: [
      create_location(None, EventLocation.verdant_altar, "", EventItem.verdant_altar)
    ],
}