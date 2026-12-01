import logging
from random import Random
from typing import List, Dict, Any, ClassVar, Iterable, Tuple

from BaseClasses import Item, Tutorial, Location, Entrance, ItemClassification, MultiWorld, Region
from Utils import visualize_regions
from rule_builder.rules import Has
from worlds.AutoWorld import WebWorld, World
from worlds.queens_domain.Options import QueensDomainOptions
from worlds.queens_domain.Items import create_items, complete_items_by_name, item_table
from worlds.queens_domain.Locations import create_locations_and_rough_item_list, location_table
from worlds.queens_domain.Regions import create_regions, EntranceData
from worlds.queens_domain.Rules import QueensDomainRules
from worlds.queens_domain.data.items import all_filler_items
from worlds.queens_domain.data.locations import event_locations, QueensDomainLocation
from worlds.queens_domain.strings.regions_entrances import ObmuerTempleRegion

logger = logging.getLogger()


class QueensDomainItem(Item):
    game: str = "Queen's Domain"


class QueensDomainWeb(WebWorld):
    theme = "partyTime"
    tutorials = [Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up the Queen's Domain randomizer connected to an Archipelago Multiworld",
        "English",
        "setup_en.md",
        "setup/en",
        ["put contributors here"]
    )]


class QueensDomainWorld(World):
    """
    Make a description idk
    """

    game = "Queen's Domain"
    topology_present = False
    item_name_to_id = {item.name: item.code for item in item_table}
    location_name_to_id = {location.name: location.location_id for location in location_table}

    item_name_groups = {
    }

    location_name_groups = {
    }

    required_client_version = (0, 6, 8)

    options_dataclass = QueensDomainOptions
    options: QueensDomainOptions
    starting_weapon: QueensDomainItem
    rough_item_list: List[str]
    web = QueensDomainWeb()
    logger = logging.getLogger()
    explicit_indirect_conditions = True
    glitches_item_name = "Glitched Item"

    passthrough: Dict[str, Any]
    using_ut: bool = False

    def __init__(self, multiworld, player):
        super(QueensDomainWorld, self).__init__(multiworld, player)
        slot_data = getattr(multiworld, "re_gen_passthrough", {}).get("Queen's Domain")
        if slot_data:
            self.seed = slot_data.get("ut_seed")
            self.using_ut = True
        else:
            self.seed = self.random.getrandbits(64)
        self.random = Random(self.seed)
        self.custom_class_name = ""
        self.custom_class_description = ""
        self.custom_class_stats = {}

    def create_item(self, name: str, override_classification: ItemClassification = None) -> "QueensDomainItem":
        if name == self.glitches_item_name:
            return QueensDomainItem(name, ItemClassification.progression_skip_balancing, None, self.player)
        item_id: int = self.item_name_to_id[name]

        if override_classification is None:
            override_classification = complete_items_by_name[name].classification

        return QueensDomainItem(name, override_classification, item_id, player=self.player)

    def create_event(self, event: str):
        return Item(event, ItemClassification.progression_skip_balancing, None, self.player)

    def get_filler_item_name(self) -> str:
        return self.random.choice(all_filler_items)

    def set_rules(self):
        QueensDomainRules(self).set_queens_domain_rules()

    def create_items(self):
        excluded_items = self.multiworld.precollected_items[self.player]
        slot_data = getattr(self.multiworld, "re_gen_passthrough", {}).get("Queen's Domain")
        potential_pool = create_items(self.create_item, self.rough_item_list, excluded_items, self.random)

        self.multiworld.itempool += potential_pool

    def create_regions(self):
        multiworld = self.multiworld
        player = self.player

        def create_region(region_name: str, exits: List[EntranceData]) -> Region:
            domain_region = Region(region_name, player, multiworld)
            true_exits = [entrance.entrance_name for entrance in exits]
            domain_region.exits = [Entrance(player, true_exit, domain_region) for true_exit in true_exits]
            return domain_region

        world_regions, world_entrances = create_regions(create_region, multiworld)
        locations, evented_locations, self.rough_item_list = create_locations_and_rough_item_list(self.options)
        for location in locations:
            name = location.name
            location_id = location.location_id
            region: Region = world_regions[location.region]
            region.add_locations({name: location_id})

        self.multiworld.regions.extend(world_regions.values())

        self.setup_event_locations(evented_locations)
        # For now victory is getting to the raiders, just to show it generates.
        test_victory_region = self.get_region(ObmuerTempleRegion.raider_base)
        victory = Location(player, "Reach Obmuer Temple", None, test_victory_region)
        victory.place_locked_item(self.create_event("Victory"))
        test_victory_region.locations.append(victory)
        self.set_completion_rule(Has("Victory"))

    def setup_event_locations(self, evented_locations: Dict[str, List[QueensDomainLocation]]):
        for region in event_locations:
            given_region = self.get_region(region)
            for location in event_locations[region]:
                given_region.add_event(location.name, location.original_item, show_in_spoiler=True)
        for region in evented_locations:
            given_region = self.get_region(region)
            for location in evented_locations[region]:
                given_region.add_event(location.name, location.original_item)

    # Can un-comment the method to generate a .puml to see regions better when you generate.
    #def connect_entrances(self) -> None:
        # self.visualize_regions()
        # hi = True

    def visualize_regions(self):
        multiworld = self.multiworld
        player = self.player
        visualize_regions(multiworld.get_region("Menu", player), f"{multiworld.get_out_file_name_base(player)}.puml", show_locations=False)

    def fill_slot_data(self) -> Dict[str, Any]:
        slot_data = {
            "ut_seed": self.seed,
            "seed": self.random.randrange(1000000000),  # Seed should be max 9 digits
            "client_version": "0.0.1",
            "randomized_objects": self.options.randomized_objects.value,
        }

        return slot_data

    def interpret_slot_data(self, slot_data: Dict[str, Any]) -> Dict[str, Any]:
        return slot_data
