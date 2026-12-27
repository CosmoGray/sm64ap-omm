"""Blocksanity: every breakable !-block is a location (1-Up blocks use the "exclamation_boxes" locations).

The block table comes from Spicy Mycena 64 by Alchav. Generated, together with the game's sm64ap_blocks.inc."""
from .Items import sm64ex_base_id

# Must match SM64AP_BLOCK_LOCATION_BASE in the game
BLOCK_LOCATION_BASE: int = sm64ex_base_id + 800

# name, region, what it asks for beyond reaching the region (Rules.py syntax)
BLOCKS: list[tuple[str, str, str]] = [
    ('BBH: Back Entrance Vanish Cap Block', "Big Boo's Haunt", 'VC'),
    ('BBH: Second Floor Vanish Cap Block', "Big Boo's Haunt", 'VC & {{BBH: Seek the 8 Red Coins}}'),
    ('BBH: 10 Coins Block', "Big Boo's Haunt", ''),
    ('BBH: Secret Room Vanish Cap Block', "Big Boo's Haunt", 'VC & {BBH: Third Floor}'),
    ('BitDW: Metal Cap Block', 'Bowser in the Dark World', 'MC'),
    ('BitDW: 3 Coins Block', 'Bowser in the Dark World', ''),
    ('BitFS: 10 Coins Block', 'Bowser in the Fire Sea', '{BitFS: Upper}'),
    ('BitFS: 3 Coins Block', 'Bowser in the Fire Sea', 'CL/WK'),
    ('BoB: Near Flower Patches Wing Cap Block', 'Bob-omb Battlefield', 'WC'),
    ('BoB: Wooden Ramp Wing Cap Block', 'Bob-omb Battlefield', 'WC'),
    ('BoB: Island Wing Cap Block', 'Bob-omb Battlefield', 'WC & {BoB: Island}'),
    ('BoB: Shoot to the Island in the Sky Star Block', 'Bob-omb Battlefield', '{{BoB: Shoot to the Island in the Sky}}'),
    ('CotMC: First Metal Cap Block', 'Cavern of the Metal Cap', 'MC'),
    ('CotMC: Near Switch Metal Cap Block', 'Cavern of the Metal Cap', 'MC'),
    ('DDD: Metal Cap Block', 'Dire, Dire Docks', 'MC'),
    ('DDD: Vanish Cap Block', 'Dire, Dire Docks', 'VC'),
    ('HMC: Beginning Metal Cap Block', 'Hazy Maze Cave', 'MC'),
    ('HMC: Metal-Head Mario Can Move Metal Cap Block', 'Hazy Maze Cave', 'MC & {{HMC: Metal-Head Mario Can Move!}}'),
    ('HMC: Toxic Maze Near Twin Monty Mole Holes Metal Cap Block', 'Hazy Maze Cave', 'MC & {{HMC: Navigating the Toxic Maze}}'),
    ('HMC: Toxic Maze Near Bats Metal Cap Block', 'Hazy Maze Cave', 'MC & {{HMC: Navigating the Toxic Maze}}'),
    ('HMC: Toxic Maze Near Empty Alcove Metal Cap Block', 'Hazy Maze Cave', 'MC & {{HMC: Navigating the Toxic Maze}}'),
    ('JRB: Beginning Metal Cap Block', 'Jolly Roger Bay', 'MC'),
    ('JRB: 3 Coins Block', 'Jolly Roger Bay', ''),
    ('JRB: Ocean Cave Metal Cap Block', 'Jolly Roger Bay', 'MC'),
    ('JRB: Blast to the Stone Pillar Star Block', 'Jolly Roger Bay', '{{JRB: Blast to the Stone Pillar}}'),
    ('JRB: Purple Switch Metal Cap Block', 'Jolly Roger Bay', 'MC & {JRB: Upper}'),
    ('JRB: Plunder in the Sunken Ship Star Block', 'Jolly Roger Bay', '{{JRB: Plunder in the Sunken Ship}}'),
    ('LLL: Wing Cap Block', 'Lethal Lava Land', 'WC'),
    ('LLL: Koopa Shell Block', 'Lethal Lava Land', ''),
    ('PSS: Star Block', "The Princess's Secret Slide", ''),
    ('RR: Somewhere Over the Rainbow Star Block', 'Rainbow Ride', '{{RR: Somewhere Over the Rainbow}}'),
    ('SL: Koopa Shell Block', "Snowman's Land", ''),
    ('SL: Whirl from the Freezing Pond Star Block', "Snowman's Land", '{{SL: Whirl from the Freezing Pond}}'),
    ('SL: 3 Coins Block', "Snowman's Land", ''),
    ('SL: Vanish Cap Block', "Snowman's Land", 'VC & TJ/SF/BF/LG'),
    ('SSL: Outside Pyramid Wing Cap Block', 'Shifting Sand Land', 'WC'),
    ('SSL: Stone Structure Koopa Shell Block', 'Shifting Sand Land', 'TJ/SF/BF/WK/LG'),
    ('SSL: Stone Structure Wing Cap Block', 'Shifting Sand Land', 'WC & TJ/SF/BF/WK/LG'),
    ('SSL: Cannon Wing Cap Block', 'Shifting Sand Land', 'WC'),
    ('THI: The Tip Top of the Huge Island Star Block', 'Tiny-Huge Island', '{{THI: The Tip Top of the Huge Island}}'),
    ('THI: 3 Coins Block', 'Tiny-Huge Island', '{THI: Pipes}'),
    ('TotWC: Wing Cap Block', 'Tower of the Wing Cap', 'WC'),
    ('TTC: Above Timed Jumps on Moving Bars 3 Coins Block', 'Tick Tock Clock', '{TTC: Top}'),
    ('TTC: First Pendulum 3 Coins Block', 'Tick Tock Clock', '{TTC: Lower}'),
    ('TTC: Top Clock Hand 10 Coins Block', 'Tick Tock Clock', '{TTC: Top}'),
    ('TTC: Above Four Moving Bars 10 Coins Block', 'Tick Tock Clock', '{TTC: Top}'),
    ('TTC: Past Three Spinners 3 Coins Block', 'Tick Tock Clock', '{TTC: Top}'),
    ('TTC: Top Central Platform 10 Coins Block', 'Tick Tock Clock', '{TTC: Top}'),
    ('TTC: Below Red Coin Spinners 10 Coins Block', 'Tick Tock Clock', '{TTC: Lower}'),
    ('TTC: Heave-ho First 3 Coins Block', 'Tick Tock Clock', '{TTC: Upper}'),
    ('TTC: Above Red Coin Spinners 3 Coins Block', 'Tick Tock Clock', '{TTC: Upper}'),
    ('TTC: Heave-ho Second 3 Coins Block', 'Tick Tock Clock', '{TTC: Upper}'),
    ('TTC: Beneath the Thwomp 10 Coins Block', 'Tick Tock Clock', '{TTC: Top}'),
    ('VCutM: Bottom of Slide Vanish Cap Block', 'Vanish Cap under the Moat', 'VC'),
    ('VCutM: 3 Coins Block', 'Vanish Cap under the Moat', 'LG/TJ/BF/SF'),
    ('VCutM: Near Switch Vanish Cap Block', 'Vanish Cap under the Moat', 'VC & {{Vanish Cap Under the Moat Switch}}'),
    ('WDW: Push Block 10 Coins Block', 'Wet-Dry World', ''),
    ('WDW: Shocking Arrow Lifts Star Block', 'Wet-Dry World', '{{WDW: Shocking Arrow Lifts!}}'),
    ('WDW: Push Block 3 Coins Block', 'Wet-Dry World', '{WDW: Top}'),
    ('WDW: Pedestal 10 Coins Block', 'Wet-Dry World', 'SF/BF/TJ & {WDW: Top}'),
    ('WDW: Top of Express Elevator 10 Coins Block', 'Wet-Dry World', '{WDW: Top}'),
    ("WDW: Top o' the Town Star Block", 'Wet-Dry World', "{{WDW: Top o' the Town}}"),
    ('WDW: Wooden Structure 3 Coins Block', 'Wet-Dry World', '{WDW: Top}'),
    ('WDW: Downtown Vanish Cap Block', 'Wet-Dry World', 'VC & {WDW: Downtown}'),
    ('WDW: Metal Cap Block', 'Wet-Dry World', 'MC & {WDW: Downtown}'),
    ('WDW: Quick Race Through Downtown Star Vanish Cap Block', 'Wet-Dry World', 'VC & {WDW: Downtown}'),
    ('WF: Metal Cap Block', "Whomp's Fortress", 'MC'),
    ('WMotR: Highest Cloud Wing Cap Block', 'Wing Mario over the Rainbow', 'TJ+WC'),
    ('WMotR: Below the Pole Cloud Wing Cap Block', 'Wing Mario over the Rainbow', 'TJ+WC'),
    ('WMotR: Starting Cloud Wing Cap Block', 'Wing Mario over the Rainbow', 'WC'),
    ('WMotR: Lowest Cloud Wing Cap Block', 'Wing Mario over the Rainbow', 'TJ+WC'),
    ('WMotR: Bob-omb Buddy Platform Wing Cap Block', 'Wing Mario over the Rainbow', 'TJ+WC'),
    ('WMotR: Overlooking Bob-omb Buddy Cloud Wing Cap Block', 'Wing Mario over the Rainbow', 'TJ+WC'),
]

block_location_table: dict[str, int] = {name: BLOCK_LOCATION_BASE + i for i, (name, _region, _rule) in enumerate(BLOCKS)}


def create_block_locations(multiworld, options, player):
    if not options.blocksanity:
        return
    from .Locations import SM64Location  # imported here: Locations imports this module for its table
    for name, region_name, _rule in BLOCKS:
        region = multiworld.get_region(region_name, player)
        region.locations.append(SM64Location(player, name, block_location_table[name], region))
