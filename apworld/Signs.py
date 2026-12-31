"""Sign-sanity: the first time each sign is read is a location.

The game's copy of this table (sm64ap_signs.inc) is made from it by tools/make_signs.py."""
from .Items import sm64ex_base_id, action_item_data_table

# Must match SM64AP_SIGN_LOCATION_BASE in the game
SIGN_LOCATION_BASE: int = sm64ex_base_id + 900

# Which moves it takes to get to this sign is not certain: every randomized vanilla move is asked for
UNSURE = "UNSURE"

# name, level, area, (x, y, z), region, what it asks for beyond reaching the region (Rules.py syntax, UNSURE, or
# STARS<n> for a castle door)
SIGNS: list[tuple] = [
    # Castle
    ("Castle: Welcome Sign", "castle_grounds", 1, (-1566, 260, 3503), "Menu", ""),
    ("Castle: Swimming Sign", "castle_grounds", 1, (1740, 35, 2500), "Menu", ""),
    ("Castle: Climbing Sign", "castle_grounds", 1, (-4666, 260, 922), "Menu", ""),
    ("Castle: Hill Sign", "castle_grounds", 1, (5288, 722, -800), "Menu", ""),
    ("Castle: Courtyard Triple Jump Sign", "castle_courtyard", 1, (3180, 20, 330), "Menu", ""),
    ("Castle: Courtyard Backflip Sign", "castle_courtyard", 1, (-3180, 20, 330), "Menu", ""),
    ("Castle: Courtyard Shy Boos Sign", "castle_courtyard", 1, (300, 0, -3600), "Menu", ""),
    ("Castle: Courtyard Body Slide Sign", "castle_courtyard", 1, (-300, 0, -3600), "Menu", ""),
    ("Castle: Lobby Jumping Lesson Sign", "castle_inside", 1, (-3185, 205, -410), "Menu", ""),
    ("Castle: Lobby Leaving a Course Sign", "castle_inside", 1, (-3185, 205, -51), "Menu", ""),
    ("Castle: Lobby Somersault Sign", "castle_inside", 1, (-2278, -410, -3002), "Menu", ""),
    ("Castle: Lobby Invisible Walls Sign", "castle_inside", 1, (435, 0, -1137), "Menu", "STARS1"),
    ("Castle: Lobby Peach's Castle Sign", "castle_inside", 1, (1178, 614, -2434), "Menu", "STARS1"),
    ("Castle: Lobby Cap Blocks Sign", "castle_inside", 1, (1670, 307, -1144), "Jolly Roger Bay Door", ""),
    ("Castle: Upstairs Quiet Hallway Sign", "castle_inside", 2, (164, 1203, 2278), "Second Floor", ""),
    ("Castle: Basement Pillars Sign", "castle_inside", 3, (6400, -1178, -1270), "Basement", ""),
    # Bob-omb Battlefield
    ("BoB: Punching Sign", "bob", 1, (-4000, 0, 6050), "Bob-omb Battlefield", ""),
    ("BoB: Reading Signs Sign", "bob", 1, (-4000, 0, 6300), "Bob-omb Battlefield", ""),
    ("BoB: Cap Blocks Sign", "bob", 1, (66, 0, 6977), "Bob-omb Battlefield", ""),
    ("BoB: Camera Sign", "bob", 1, (-3110, 104, 5064), "Bob-omb Battlefield", ""),
    ("BoB: Chain Chomp Warning Sign", "bob", 1, (1230, 768, 3258), "Bob-omb Battlefield", ""),
    ("BoB: Star Marker Sign", "bob", 1, (-6020, 768, 2957), "Bob-omb Battlefield", ""),
    ("BoB: Ground Pound Sign", "bob", 1, (-3530, 1415, 430), "Bob-omb Battlefield", ""),
    ("BoB: Flying Sign", "bob", 1, (-7000, 1024, -2099), "Bob-omb Battlefield", ""),
    ("BoB: No Visitors Sign", "bob", 1, (-2224, 990, -4359), "Bob-omb Battlefield", ""),
    ("BoB: Ledge Hanging Sign", "bob", 1, (6860, 2041, -6640), "Bob-omb Battlefield", ""),
    ("BoB: Coin Collecting Sign", "bob", 1, (3911, 3529, -7081), "Bob-omb Battlefield", ""),
    ("BoB: Island Wing Cap Sign", "bob", 1, (3394, 3072, 1846), "BoB: Island", ""),
    ("BoB: Island Secrets Sign", "bob", 1, (5053, 3073, 2180), "BoB: Island", ""),
    # Whomp's Fortress
    ("WF: Sleeping Sign", "wf", 1, (4200, 256, 5160), "Whomp's Fortress", ""),
    ("WF: Star Marker Sign", "wf", 1, (4800, 256, 3000), "Whomp's Fortress", ""),
    ("WF: Blue Coin Block Sign", "wf", 1, (-2932, 386, -157), "Whomp's Fortress", ""),
    ("WF: Cap Blocks Sign", "wf", 1, (2930, 1075, -3740), "Whomp's Fortress", ""),
    ("WF: Narrow Path Sign", "wf", 1, (3460, 2304, -40), "Whomp's Fortress", ""),
    ("WF: Narrow Bridge Sign", "wf", 1, (1600, 2560, 2600), "Whomp's Fortress", ""),
    ("WF: Climbing Sign", "wf", 1, (-2705, 2560, 59), "Whomp's Fortress", ""),
    ("WF: Observation Platform Sign", "wf", 1, (-2540, 2560, -900), "Whomp's Fortress", ""),
    # Jolly Roger Bay
    ("JRB: Diving Warning Sign", "jrb", 1, (-6325, 1126, 1730), "Jolly Roger Bay", ""),
    ("JRB: Cap Blocks Sign", "jrb", 1, (-6910, 1120, 2380), "Jolly Roger Bay", ""),
    ("JRB: Climbing Sign", "jrb", 1, (-2552, 1331, 6573), "Jolly Roger Bay", ""),
    ("JRB: Cave Treasure Chests Sign", "jrb", 1, (-900, -2966, -2200), "Jolly Roger Bay", ""),
    ("JRB: Keep Out Sign", "jrb", 1, (5290, -2966, -4740), "Jolly Roger Bay", ""),
    # Cool, Cool Mountain
    ("CCM: Summit Crevasse Sign", "ccm", 1, (-2412, 2912, -878), "Cool, Cool Mountain", ""),
    ("CCM: Cabin Chimney Sign", "ccm", 1, (-1060, 2560, -1840), "Cool, Cool Mountain", ""),
    ("CCM: Midway Crevasse Sign", "ccm", 1, (1900, -1535, 3500), "Cool, Cool Mountain", ""),
    ("CCM: Strong Gusts Sign", "ccm", 1, (-1037, -3583, 5872), "Cool, Cool Mountain", ""),
    ("CCM: Long Jump Slope Sign", "ccm", 1, (-4350, -4864, -4813), "Cool, Cool Mountain", ""),
    ("CCM: Wall Kick Sign", "ccm", 1, (-309, -4889, -3690), "Cool, Cool Mountain", ""),
    ("CCM: Snow Slide Sign", "ccm", 2, (-5320, 6656, -6540), "Cool, Cool Mountain", ""),
    # Big Boo's Haunt
    ("BBH: Vanish Cap Sign", "bbh", 1, (-800, -204, 2915), "Big Boo's Haunt", ""),
    ("BBH: Ghoul Medal Sign", "bbh", 1, (400, -204, 3057), "Big Boo's Haunt", ""),
    ("BBH: Shy Boos Sign", "bbh", 1, (2026, -204, 2966), "Big Boo's Haunt", ""),
    ("BBH: Running in Circles Sign", "bbh", 1, (-1546, -204, 4813), "Big Boo's Haunt", ""),
    # Hazy Maze Cave
    ("HMC: Entrance Directions Sign", "hmc", 1, (-6060, 2048, 5960), "Hazy Maze Cave", ""),
    ("HMC: Entrance Ground Pound Sign", "hmc", 1, (-6770, 1845, 4577), "Hazy Maze Cave", ""),
    ("HMC: Underground Lake Sign", "hmc", 1, (500, -4300, 3644), "Hazy Maze Cave", ""),
    ("HMC: Work Elevator Pole Sign", "hmc", 1, (838, 2052, 3580), "Hazy Maze Cave", ""),
    ("HMC: Work Elevator Warning Sign", "hmc", 1, (2006, 0, 6713), "Hazy Maze Cave", ""),
    ("HMC: Automatic Elevator Sign", "hmc", 1, (510, 0, 5380), "Hazy Maze Cave", ""),
    ("HMC: Elevator Area Sign", "hmc", 1, (2510, 0, 2800), "Hazy Maze Cave", ""),
    ("HMC: Strange Cloud Sign", "hmc", 1, (2500, 217, 50), "Hazy Maze Cave", ""),
    ("HMC: Metal Cap Block Sign", "hmc", 1, (2900, 217, 50), "Hazy Maze Cave", ""),
    ("HMC: Maze Junction Sign", "hmc", 1, (-3184, 0, 699), "Hazy Maze Cave", ""),
    ("HMC: Maze Exit Sign", "hmc", 1, (5439, 0, 2785), "Hazy Maze Cave", ""),
    ("HMC: Black Hole Sign", "hmc", 1, (-3359, 1536, 298), "Hazy Maze Cave", ""),
    ("HMC: Back Junction Sign", "hmc", 1, (-3092, 2033, -7685), "Hazy Maze Cave", ""),
    ("HMC: Hanging Lesson Sign", "hmc", 1, (-4370, 2860, -2243), "Hazy Maze Cave", ""),
    # Lethal Lava Land
    ("LLL: Welcome Sign", "lll", 1, (-3728, 154, 6057), "Lethal Lava Land", ""),
    ("LLL: Running in Circles Sign", "lll", 1, (-3980, 154, 6057), "Lethal Lava Land", ""),
    ("LLL: Koopa Shell Sign", "lll", 1, (1350, 154, 5942), "Lethal Lava Land", ""),
    # Shifting Sand Land
    ("SSL: Flying Sign", "ssl", 1, (-3260, 256, 800), "Shifting Sand Land", ""),
    ("SSL: Quicksand Sign", "ssl", 1, (5130, 26, -370), "Shifting Sand Land", ""),
    ("SSL: Stone Structure Shell Sign", "ssl", 1, (5702, 614, 2974), "Shifting Sand Land", ""),
    ("SSL: Pyramid Hanging Sign", "ssl", 2, (2196, 640, -3329), "Shifting Sand Land", ""),
    ("SSL: Pyramid Four Towers Sign", "ssl", 2, (-3560, 0, -4065), "Shifting Sand Land", ""),
    # Dire, Dire Docks
    ("DDD: Secrets Sign", "ddd", 2, (3086, 110, 6120), "Dire, Dire Docks", ""),
    # Snowman's Land
    ("SL: Running in Circles Sign", "sl", 1, (4086, 1024, 400), "Snowman's Land", ""),
    ("SL: Frostbite Sign", "sl", 1, (-835, 1125, -3856), "Snowman's Land", ""),
    ("SL: Koopa Shell Sign", "sl", 1, (-5050, 1020, 6026), "Snowman's Land", ""),
    ("SL: Snowman Mountain Sign", "sl", 1, (-3600, 1024, -800), "Snowman's Land", ""),
    # Wet-Dry World
    ("WDW: Wet or Dry Sign", "wdw", 1, (-2077, 2816, -660), "Wet-Dry World", ""),
    ("WDW: Secrets Sign", "wdw", 1, (740, 3060, -3680), "Wet-Dry World", ""),
    # Tall, Tall Mountain
    ("TTM: Long Jump Sign", "ttm", 1, (622, -4331, 5466), "Tall, Tall Mountain", ""),
    ("TTM: Strong Gusts Sign", "ttm", 1, (-1126, -3448, -4400), "Tall, Tall Mountain", ""),
    ("TTM: High Winds Sign", "ttm", 1, (3644, -1304, 1422), "TTM: Middle", ""),
    # Tiny-Huge Island (area 1 is the huge island)
    ("THI: Strong Gusts Sign", "thi", 1, (6728, -2559, 1561), "THI: Pipes", ""),
    ("THI: Dizzy Post Sign", "thi", 1, (-886, -2559, 6655), "THI: Pipes", ""),
    ("THI: Koopa the Quick Sign", "thi", 1, (-2370, -511, 2320), "THI: Pipes", ""),
    # Secret areas
    ("PSS: Welcome Sign", "pss", 1, (3580, 6140, -5180), "The Princess's Secret Slide", ""),
    ("CotMC: Directions Sign", "cotmc", 1, (-71, 20, 720), "Cavern of the Metal Cap", ""),
    ("BitDW: Peach's Warning Sign", "bitdw", 1, (5940, 2765, -280), "Bowser in the Dark World", ""),
]

sign_location_table: dict[str, int] = {sign[0]: SIGN_LOCATION_BASE + i for i, sign in enumerate(SIGNS)}


def create_sign_locations(multiworld, options, player):
    if not options.sign_sanity:
        return
    from .Locations import SM64Location  # imported here: Locations imports this module for its table
    for name, _level, _area, _pos, region_name, _rule in SIGNS:
        region = multiworld.get_region(region_name, player)
        region.locations.append(SM64Location(player, name, sign_location_table[name], region))


def set_sign_rules(multiworld, options, player, move_rando_bitvec):
    if not options.sign_sanity:
        return
    from ..generic.Rules import set_rule
    from .Rules import RuleFactory  # imported here: Rules imports the location table
    factory = RuleFactory(multiworld, options, player, move_rando_bitvec)
    moves = []
    if options.enable_move_rando:
        moves = [move for move in options.move_rando_actions.value if move in action_item_data_table]
    for name, _level, _area, _pos, _region, rule in SIGNS:
        location = multiworld.get_location(name, player)
        if rule == UNSURE:
            set_rule(location, lambda state: state.has_all(moves, player))
        elif rule.startswith("STARS"):
            set_rule(location, lambda state, stars=int(rule[5:]): state.has("Power Star", player, stars))
        elif rule:
            factory.assign_rule(name, rule)
