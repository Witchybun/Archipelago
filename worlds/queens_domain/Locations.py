from typing import List

from worlds.queens_domain import QueensDomainOptions
from worlds.queens_domain.data.locations import all_locations, QueensDomainLocation, isle_of_neasied_locations, food_locations

location_table = all_locations
locations_by_name = {location.name: location for location in location_table}


def create_locations(options: QueensDomainOptions) -> List[QueensDomainLocation]:
    locations = []
    # This just builds the locations for you based on settings.
    create_base_locations(locations)
    create_food_locations(options, locations)
    return locations

def create_base_locations(locations: List[QueensDomainLocation]):
    for location in isle_of_neasied_locations:
        locations.append(location)
    # Do this for every area etc.
    return locations

def create_food_locations(options: QueensDomainOptions, locations: List[QueensDomainLocation]):
    if options.gagis_meals.value == options.gagis_meals.option_vanilla:
        # Then just return the list as-is.
        return locations
    # You can force place later.
    for location in food_locations:
        locations.append(location)
    return locations