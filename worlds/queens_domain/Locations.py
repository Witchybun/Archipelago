from typing import List, Dict

from worlds.queens_domain import QueensDomainOptions
from worlds.queens_domain.data.locations import all_locations, QueensDomainLocation, isle_of_neasied_locations

location_table = all_locations
locations_by_name = {location.name: location for location in location_table}


def create_locations_and_rough_item_list(options: QueensDomainOptions):
    locations = []
    event_locations = {}
    items = []
    # This just builds the locations for you based on settings.
    create_base_locations(locations, event_locations, items, options)
    return locations, event_locations, items

def create_base_locations(locations: List[QueensDomainLocation], event_locations: Dict[str, List[QueensDomainLocation]],
                          items: List[str], options: QueensDomainOptions):
    for location in isle_of_neasied_locations:
        if location.item_type == "Mandatory":
            # Some locations are mandatory; include them.
            add_location_and_item(location, locations, items)
            continue
        if location.item_type not in options.randomized_objects:
            # If the location is not randomized, add it to a list of eventable locations, so logic can still use the items.
            if location.region not in event_locations:
                event_locations[location.region] = []
            event_locations[location.region].append(location)
            continue
        add_location_and_item(location, locations, items)
    # Do this for every area etc.
    return locations, event_locations, items

def add_location_and_item(location: QueensDomainLocation, locations: List[QueensDomainLocation], items: List[str]):
    locations.append(location)
    items.append(location.original_item)
    return locations, items