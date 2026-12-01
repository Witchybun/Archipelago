class ItemType:
    mandatory = "Mandatory"
    main_weapon = "Main Weapons"
    throwable = "Throwables"
    accessory = "Accessories"
    consumable = "Consumables"
    reusable = "Reusable Items"
    money = "Money"
    duck = "Duck Figurines"
    lens = "Lenses"
    key = "Keys"
    book = "Books"
    necklace = "Raider Necklaces"
    meal_ticket = "Meal Tickets"
    wind_gem = "Wind Gems"
    food = "Food"
    egg = "Eggs"
    trident = "Tridents"
    # If you make up a new type just throw it into the list below also.
    all_types = [main_weapon, throwable, accessory, consumable, reusable, money, key, book, necklace, meal_ticket,
                 lens, wind_gem, duck, food, egg, trident]
    # This list is just the above, removing any types that aren't supported yet in the mod.
    supported_types = [main_weapon, throwable, accessory, consumable, reusable, money, key, book, necklace, meal_ticket,
                 lens, wind_gem, duck, food, egg, trident]

class MainWeapon:
    rusted_spear = "Rusted Spear"
    rusted_short_sword = "Rusted Short Sword"
    pandora_blade = "Pandora Blade"
    iron_first = "Iron Fist"
    #cestus = "Cestus"
    #ancient_short_sword = "Ancient Short Sword"
    black_diamond_claw = "Black Diamond Claw"
    holy_sword_endu = "Progressive Holy Sword"
    trident = "Trident"
    azure_torch = "Azure Torch"

class Throwable:
    dagger = "Throwing Dagger"
    chakram = "Chakram"
    strange_stone_block = "Strange Stone Block"
    all_throwables = [dagger, chakram, strange_stone_block]

class Accessory:
    mask_of_second_sight = "Mask of Second Sight"
    flying_mushroom_fossil = "Flying Mushroom Fossil"

class Consumable:
    dried_herb = "Dried Herb"
    elixir = "Elixir"
    roasted_ojum = "Roasted Ojum Lizard"

class Money:
    ancient_coins = "Ancient Coins"

class ReusableItem:
    travel_crystal = "Travel Crystal"
    wing_stone = "Wing Stone"
    memento_mirror = "Memento Mirror"

class KeyItem:
    dagger_belt = "Dagger Belt"
    strange_silver_etched_skull = "Strange Silver Etched Skull"
    puwema_lens = "Puwema's Lens"
    jugeki_lens = "Jigeki's Lens"
    wodaso_lens = "Wodaso's Lens"
    sipeha_lens = "Sipeha's Lens"
    energy_cell = "Energy Cell"
    small_energy_cell = "Small Energy Cell"
    wind_gem = "Wind Gem"
    storm_gem = "Storm Gem"
    endu_shrine_key = "Endu Shrine Key"
    knight_key = "Knights Expedition Chest Key"
    umbada_outpost_key = "Umbada's Trading Outpost Key"
    umbada_lost_key = "Umbada's Lost Merchandise Key"
    orange_ocre_seal_breaker = "Orange Ocre Seal Breaker"

class DuckFigurine:
    stone = "Stone Duck Figurine"

class Food:
    roasted_poultry = "Roasted Poultry"
    broiled_meat = "Broiled Meat"
    grilled_fish = "Grilled Fish"
    baked_lobster = "Baked Lobster"
    steamed_clams = "Steamed Clams"
    supreme_pizza = "Supreme Pizza"
    meal_ticket = "Meal Ticket"

class Figurine:
    stone = "Stone Duck Figurine"
    silver = "Stone Duck Figurine"
    golden = "Stone Duck Figurine"
    mechanical = "Stone Duck Figurine"
    ancient = "Stone Duck Figurine"
    figurines = [stone, silver, golden, mechanical, ancient]

class EventItem:
    central_tower_elevator = "Used Central Tower Elevator"
    blue_flame = "Tower of Knowledge Blue Flame"
    verdant_altar = "Verdant Hollow Wing Altar Activated"
    mausoleum_lobby_switch = "Mausoleum Switch to Open Front Door"
    neasied_wing_gate_switch = "Opened Neasied Blue Tower Gate from Other Side"