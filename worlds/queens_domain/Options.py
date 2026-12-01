from dataclasses import dataclass
from typing import ClassVar, Protocol

from Options import Choice, Toggle, DeathLink, PerGameCommonOptions, Range, OptionSet, OptionDict
from worlds.queens_domain.data.items import default_filler_weights
from worlds.queens_domain.strings.items import ItemType


class QueensDomainOption(Protocol):
    internal_name: ClassVar[str]


class Goal(OptionSet):
    """Choose which goal is required to complete the game.  Any ending included can be used to goal.
    If no goal is chosen, default will be to lose to Queen Siraatsu.
    Lose to Queen Siraatsu: Beat Queen Siraatsu without the True Holy Sword Akunra.
    Seal Queen Siraatsu: Beat Enraged Queen Siraatsu.
    Destroy Siphena: Beat Soul of Siphena.
    Eat Siphena: Eat Soul of Siphena.
    Get Stickbugged: Open the chest at the top of Tower of Knowledge."""
    internal_name = "goal"
    display_name = "Goal"
    valid_keys = ["Lose to Queen Siraatsu", "Seal Queen Siraatsu", "Destroy Siphena", "Eat Siphena", "Get Stickbugged"]
    default = ["Lose to Queen Siraatsu"]


class RandomizedObjects(OptionSet):
    """Which items in the game will be randomized.  If not included, the locations for these particular items will be vanilla.
    Note that any items required to normally beat the game are mandatory, and are always randomized (Holy Sword Endu, Wind Gems, etc)
    Main Weapons: Weapons held in the main hand.
    Throwables: Throwing items, such as daggers, grenades, etc.
    Accessories: All accessories worn by the player.
    Consumables: Healing items (health and statuses).
    Reusable Items: Items which can be re-used, unlike consumables.
    Money: Whatever coins exist in the world.
    Duck Figurines: The figurines usually given after beating certain bosses.
    Lenses: The lens items attached to the Mask of Second Sight.
    Keys: Literal keys used to open doors and chests.
    Books: Books scattered about the game.
    Raider Necklaces: Necklaces found on raider bodies.
    Meal Tickets: Tickets given for finding food items in the world.
    Wind Gems: Gems socketed into the Holy Sword Endu.  The Storm Gem is included.
    Food: Food items consumed for stats.  Includes the Supreme Pizzas.
    Eggs: The hidden eggs throughout the world.
    Tridents: The trident items.  Includes the result of breaking the Trident spear though not the weapon itself."""
    internal_name = "randomized_objects"
    display_name = "Randomized Objects"
    valid_keys = ItemType.all_types
    default = ItemType.all_types


class RequiredSkulls(Range):
    """Determines how many silver skulls are required to goal on Eat Siphena.  Does nothing otherwise."""
    internal_name = "required_skulls"
    display_name = "Required Skulls"
    range_start = 1
    range_end = 69
    default = 69

class LogicalCestus(Toggle):
    """Adds the Cestus and Black Diamond Claw to platforming logic."""
    internal_name = "logical_cestus"
    display_name = "logical_cestus"


class LogicalThrust(Toggle):
    """Adds the Pandora Sword, Ancient Short Sword, and Iron Fist to platforming logic for their thrust.
    Iron Fist's thrusts only go up to 4, based on energy cells."""
    internal_name = "logical_thrust"
    display_name = "Logical Thrust"


class IncludeRustedShortSword(Toggle):
    """If logical thrust is on, this includes the Rusted Short Sword's one thrust.
    This is a temporary weapon which loses the lunge on evolution.
    Evolving the weapon can cause a softlock, you have been warned."""
    internal_name = "include_rusted"
    display_name = "Include Rusted Short Sword"

# It seems a bit silly but yes, you need to add the above to this in order for it to actually be referenced.
@dataclass
class QueensDomainOptions(PerGameCommonOptions):
    goal: Goal
    randomized_objects: RandomizedObjects
    required_skulls: RequiredSkulls
    logical_cestus: LogicalCestus
    logical_thrust: LogicalThrust
    include_rusted: IncludeRustedShortSword
