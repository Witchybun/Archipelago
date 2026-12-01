from entrance_rando import EntranceType
from dataclasses import dataclass, field
from typing import List, Tuple, Dict, Optional, Protocol, Iterable

from BaseClasses import MultiWorld, Region, Entrance

from worlds.queens_domain.strings.regions_entrances import NeasiedRegion, NeasiedEntrance, DarkHallsRegion, \
    DeimpoMausoleumRegion, TowerOfKnowledgeRegion, WingAltarEntrance, PetrifiedGardenRegion, VerdantHollowRegion, \
    WingAltarRegion, ObmuerTempleRegion, VerdantHollowEntrance, PetrifiedGardenEntrance

@dataclass(frozen=True)
class EntranceData:
    entrance_name: str
    region_exit: str
    randomized: bool = False
    dead_end: bool = False
    type: EntranceType = EntranceType.ONE_WAY

@dataclass(frozen=True)
class RegionData:
    name: str
    exits: List[EntranceData] = field(default_factory=list)


class RegionFactory(Protocol):
    def __call__(self, name: str, regions: List[EntranceData]) -> Region:
        raise NotImplementedError


# Format is Region name, list of entrances.
# Entrance format is name of entrance, connecting region.
# The method below stitches them together generically.
queens_domain_regions = [
    # Perhaps this can be randomized later with randomized start.
    # Menu and Warping
    # ----------------
    RegionData("Menu", [
        EntranceData("Menu to Isle of Neasied Start", NeasiedRegion.starting_soldier_camp),
        # Once the player gets the item that lets them warp to an altar, they can use it immediately.
        EntranceData(WingAltarEntrance.menu_to_warp_menu, WingAltarRegion.menu),
    ]),
    RegionData(WingAltarRegion.menu, [
        EntranceData(WingAltarEntrance.warp_to_neasied, NeasiedRegion.wing_altar),
        EntranceData(WingAltarEntrance.warp_to_verdant_hollow, VerdantHollowRegion.main_lower),
        EntranceData(WingAltarEntrance.warp_to_petrified_garden, PetrifiedGardenRegion.main_upper),
    ]),
    # Isle of Neasied
    # ---------------
    RegionData(NeasiedRegion.starting_soldier_camp, [
        EntranceData(NeasiedEntrance.camp_to_beach, NeasiedRegion.secret_eye_beach),
        EntranceData(NeasiedEntrance.camp_to_main_lower, NeasiedRegion.main_lower_area),
        EntranceData(NeasiedEntrance.camp_to_verdant_hollow, VerdantHollowRegion.main_lower),
    ]),
    # Regions can have dead ends.  Fine when there's no option to start there.
    RegionData(NeasiedRegion.secret_eye_beach),
    RegionData(NeasiedRegion.main_lower_area, [
        # Seems redundant but if you make an option for new starting region, having back paths is important.
        EntranceData(NeasiedEntrance.main_lower_to_camp, NeasiedRegion.starting_soldier_camp),
        EntranceData(NeasiedEntrance.main_lower_to_tomb, NeasiedRegion.early_tomb),
        EntranceData(NeasiedEntrance.main_lower_to_tower_path, NeasiedRegion.path_to_tower),
        EntranceData(NeasiedEntrance.main_to_sanctuary, NeasiedRegion.endu_sanctuary),
        EntranceData(NeasiedEntrance.main_lower_to_central_blue, NeasiedRegion.central_blue_flame_tower),
        EntranceData(NeasiedEntrance.main_lower_to_mausoleum, DeimpoMausoleumRegion.lobby_lower),
        EntranceData(NeasiedEntrance.main_lower_to_raider_base, ObmuerTempleRegion.raider_base),
        EntranceData(NeasiedEntrance.main_lower_to_shop, NeasiedRegion.duck_shop),
    ]),
    RegionData(NeasiedRegion.central_blue_flame_tower, [
        EntranceData(NeasiedEntrance.central_blue_to_warp, NeasiedRegion.wing_altar),
        EntranceData(NeasiedEntrance.central_blue_to_dark_hall_elevator, DarkHallsRegion.neasied_elevator),
        EntranceData(NeasiedEntrance.central_blue_to_main_lower, NeasiedRegion.main_lower_area),
        EntranceData(NeasiedEntrance.central_blue_to_lower_graveyard, NeasiedRegion.lower_graveyard),
    ]),
    RegionData(NeasiedRegion.endu_sanctuary),
    RegionData(NeasiedRegion.early_tomb),
    RegionData(NeasiedRegion.path_to_tower, [
        EntranceData(NeasiedEntrance.tower_path_to_main_lower, NeasiedRegion.main_lower_area),
        EntranceData(NeasiedEntrance.tower_path_to_tower_lobby, TowerOfKnowledgeRegion.lobby),
    ]),
    RegionData(NeasiedRegion.wing_altar, [
        EntranceData(NeasiedEntrance.warp_to_warp_menu, WingAltarRegion.menu),
        EntranceData(NeasiedEntrance.warp_to_central_blue, NeasiedRegion.central_blue_flame_tower),
    ]),
    # I usually leave the region info that is about the connected to regions in their own sections.  So I don't do Mausoleum Lobby Lower etc yet.
    # I add a between for the graveyard, the main floor and the bridge since its possible a player could reach the bridge from starting tower.
    RegionData(NeasiedRegion.lower_graveyard, [
        EntranceData(NeasiedEntrance.lower_graveyard_to_middle_graveyard, NeasiedRegion.middle_graveyard),
        EntranceData(NeasiedEntrance.lower_graveyard_to_graveyard_boss, NeasiedRegion.graveyard_boss),
        EntranceData(NeasiedEntrance.lower_graveyard_to_main_lower, NeasiedRegion.main_lower_area),
        EntranceData(NeasiedEntrance.lower_graveyard_to_egg, NeasiedRegion.orbewa_egg_bridge),
    ]),
    RegionData(NeasiedRegion.orbewa_egg_bridge),
    RegionData(NeasiedRegion.graveyard_boss),
    RegionData(NeasiedRegion.middle_graveyard, [
        EntranceData(NeasiedEntrance.middle_graveyard_to_mossy_golem, NeasiedRegion.mossy_golem_cliff),
        EntranceData(NeasiedEntrance.middle_graveyard_to_higher_graveyard, NeasiedRegion.upper_graveyard),
        EntranceData(NeasiedEntrance.middle_graveyard_to_lower_graveyard, NeasiedRegion.lower_graveyard),
        EntranceData(NeasiedEntrance.middle_graveyard_to_blue_flame_tower, NeasiedRegion.graveyard_blue_flame_tower),
    ]),
    RegionData(NeasiedRegion.mossy_golem_cliff),
    RegionData(NeasiedRegion.graveyard_blue_flame_tower),
    RegionData(NeasiedRegion.upper_graveyard, [
        EntranceData(NeasiedEntrance.upper_graveyard_to_bridge, NeasiedRegion.upper_left_mausoleum_bridge),
        EntranceData(NeasiedEntrance.upper_graveyard_to_middle_graveyard, NeasiedRegion.middle_graveyard),
    ]),
    RegionData(NeasiedRegion.upper_left_mausoleum_bridge, [
        EntranceData(NeasiedEntrance.bridge_to_upper_graveyard, NeasiedRegion.upper_graveyard),
        EntranceData(NeasiedEntrance.bridge_to_mausoleum_roof, NeasiedRegion.mausoleum_roof),
        EntranceData(NeasiedEntrance.bridge_to_tower, TowerOfKnowledgeRegion.broken_bridge),
        EntranceData(NeasiedEntrance.bridge_to_plateau_hole, NeasiedRegion.plateau_well),
        EntranceData(NeasiedEntrance.bridge_to_mechanical_spiders, DeimpoMausoleumRegion.mechanical_spider_pit),
    ]),
    RegionData(NeasiedRegion.plateau_well),
    RegionData(NeasiedRegion.mausoleum_roof, [
       EntranceData(NeasiedEntrance.roof_to_mechanical_house, NeasiedRegion.mechanical_house_archipelago),
        EntranceData(NeasiedEntrance.roof_to_duck, NeasiedRegion.duck_island),
    ]),
    RegionData(NeasiedRegion.mechanical_house_archipelago),
    RegionData(NeasiedRegion.duck_island, [
        EntranceData(NeasiedEntrance.duck_island_to_shop, NeasiedRegion.duck_shop),
    ]),
    RegionData(NeasiedRegion.duck_shop, [
        EntranceData(NeasiedEntrance.duck_shop_to_island, NeasiedRegion.duck_island),
    ]),

    # Obmeur Temple
    # -------------
    RegionData(ObmuerTempleRegion.raider_base),
    # Tower of Knowledge
    # ------------------
    RegionData(TowerOfKnowledgeRegion.lobby),
    RegionData(TowerOfKnowledgeRegion.broken_bridge),
    # Deimpo Mausoleum
    # ----------------
    RegionData(DeimpoMausoleumRegion.lobby_lower),
    RegionData(DeimpoMausoleumRegion.mechanical_spider_pit),
    # Dark Halls
    # ----------
    RegionData(DarkHallsRegion.neasied_elevator),
    # Verdant Hollow
    # --------------
    RegionData(VerdantHollowRegion.main_lower, [
        EntranceData(VerdantHollowEntrance.main_lower_to_warp, WingAltarRegion.menu),
    ]),
    # Petrified Garden
    # ----------------
    RegionData(PetrifiedGardenRegion.main_upper, [
        EntranceData(PetrifiedGardenEntrance.main_upper_to_warp, WingAltarRegion.menu),
    ]),

]

queens_domain_entrances: List[EntranceData] = []
for region_data_info in queens_domain_regions:
    queens_domain_entrances.extend(region_data_info.exits)


def create_regions(region_factory: RegionFactory, multiworld: MultiWorld) -> Tuple[Dict[str, Region], Dict[str, Entrance]]:
    final_regions = queens_domain_regions
    regions: Dict[str, Region] = {region.name: region_factory(region.name, region.exits) for region in
                                  final_regions}
    entrances: Dict[str, Entrance] = {}
    for region in regions.values():
        for entrance in region.exits:
            multiworld.register_indirect_condition(region, entrance)
            entrances[entrance.name] = entrance

    for connection in queens_domain_entrances:
        if connection.entrance_name in entrances:
            entrances[connection.entrance_name].randomization_type = connection.type
            entrances[connection.entrance_name].connect(regions[connection.region_exit])
    return regions, entrances
