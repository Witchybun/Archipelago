import dataclasses

from BaseClasses import CollectionState
from typing import Dict, List, TYPE_CHECKING, Any, override

from NetUtils import JSONMessagePart
from rule_builder.options import OptionFilter
from rule_builder.rules import False_, True_, Rule, HasAll, HasAny, CanReachRegion, Has, CanReachLocation
from .strings.items import MainWeapon, KeyItem, Throwable, Accessory, Figurine, EventItem
from .strings.locations import NeasiedLocation
from .strings.regions_entrances import NeasiedEntrance, WingAltarEntrance

if TYPE_CHECKING:
    from . import QueensDomainWorld


class QueensDomainRules:
    player: int
    world: "QueensDomainWorld"
    entrance_rules: Dict[str, Rule[Any]]
    location_rules: Dict[str, Rule[Any]]

    def __init__(self, world: "QueensDomainWorld") -> None:
        self.player = world.player
        self.world = world
        self.world.options = world.options

        self.entrance_rules = {
            # Warps
            WingAltarEntrance.warp_to_verdant_hollow: Has(EventItem.verdant_altar),
            # Isle of Neasied
            NeasiedEntrance.camp_to_main_lower: self.can_break_wall(),
            NeasiedEntrance.camp_to_beach: self.HasDashCount(1),
            NeasiedEntrance.main_lower_to_shop: HasAny(*Figurine.figurines),
            NeasiedEntrance.main_to_sanctuary: Has(KeyItem.endu_shrine_key),
            NeasiedEntrance.main_lower_to_tomb: HasAny(*Throwable.all_throwables), # Is this true?  Can a grenade hit the button?
            NeasiedEntrance.main_lower_to_central_blue: self.HasDashCount(1) | Has(EventItem.central_tower_elevator), # These rules could be expanded with better rules for Pandora Blade and others.
            NeasiedEntrance.main_lower_to_tower_path: self.HasDashCount(1),
            #NeasiedEntrance.main_lower_to_mausoleum: Has(EventItem.mausoleum_lobby_switch), # Made up stand-in item.  Can be made real later.
            NeasiedEntrance.central_blue_to_warp: Has(EventItem.neasied_wing_gate_switch),
            NeasiedEntrance.central_blue_to_lower_graveyard: self.HasDashCount(1),
            NeasiedEntrance.lower_graveyard_to_middle_graveyard: self.HasDashCount(1),
            NeasiedEntrance.lower_graveyard_to_egg: self.HasDashCount(1),
            #NeasiedEntrance.middle_graveyard_to_higher_graveyard: Has(Accessory.flying_mushroom_fossil),
            NeasiedEntrance.middle_graveyard_to_blue_flame_tower: self.HasDashCount(2),
            NeasiedEntrance.main_lower_to_raider_base: self.HasDashCount(2),
            #NeasiedEntrance.upper_graveyard_to_bridge: Has(Accessory.flying_mushroom_fossil),
            NeasiedEntrance.bridge_to_mausoleum_roof: self.HasDashCount(2),
            NeasiedEntrance.bridge_to_tower: self.HasDashCount(3),
        }

        self.location_rules = {
        }

    def can_break_wall(self):
        return True_()  # Honestly there should be a starting weapon or just remove this dumb wall.

    # Rule Builder lets you make custom rules for more complicated things.
    # Still new to this one but its helpful for UT.
    @dataclasses.dataclass()
    class HasDashCount(Rule["QueensDomainWorld"], game="Queen's Domain"):

        dash_count: int

        @override
        def _instantiate(self, world: "QueensDomainWorld") -> Rule.Resolved:
            # caching_enabled only needs to be passed in when your world inherits from CachedRuleBuilderWorld
            return self.Resolved(self.dash_count, player=world.player)

        class Resolved(Rule.Resolved):
            dash_count: int

            @override
            def _evaluate(self, state: CollectionState) -> bool:
                dashes = state.count(MainWeapon.holy_sword_endu, self.player)
                if self.dash_count < dashes:
                    return False
                return True

            # Won't lie don't know how this part works lmao
            @override
            def item_dependencies(self) -> dict[str, set[int]]:
                item_lookup = {
                    MainWeapon.holy_sword_endu: {id(self)},
                    KeyItem.wind_gem: {id(self)},
                }
                return item_lookup

            @override
            def explain_json(self, state: CollectionState | None = None) -> list[JSONMessagePart]:
                # this method can be overridden to display custom explanations
                return [
                    {"type": "color", "color": "green" if state and self(state) else "salmon",
                     "text": "Can wind dash enough times"},
                ]


    def set_queens_domain_rules(self) -> None:
        multiworld = self.world.multiworld
        for region in multiworld.get_regions(self.player):
            for entrance in region.entrances:
                if entrance.name in self.entrance_rules:
                    self.world.set_rule(entrance, self.entrance_rules[entrance.name])
            for loc in region.locations:
                if loc.name in self.location_rules:
                    self.world.set_rule(loc, self.location_rules[loc.name])
