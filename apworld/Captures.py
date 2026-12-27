"""Capture-sanity: the first capture of each enemy type is a location.

Yoshi has none: OMM only lets Mario capture him after every other capture, on the castle roof, with 120 stars."""
from .Items import sm64ex_base_id, OMM_CAPTURE_BITS, action_item_data_table

# Must match SM64AP_OMM_CAPTURE_LOCATION in the game (sm64ap.h): base + 700 + capture bit index
CAPTURE_LOCATION_BASE: int = sm64ex_base_id + 700

# Where each enemy is caught: any one spot is enough. A spot is a region, or "@name" for the logic of a location
# (used when the enemy only appears in later acts). A tuple asks for all of its entries.
# EASY enemies can be walked to from the start of their course. For the others, as a temporary measure, the logic
# also asks for every randomized vanilla move, since which ones are needed to reach them is not mapped.
EASY_CAPTURES: dict[str, list] = {
    "Goomba": ["Bob-omb Battlefield"],
    "Koopa": ["Tiny-Huge Island (Tiny)"],
    "Bob-omb": ["Bob-omb Battlefield"],
    "Bob-omb Buddy": ["Bob-omb Battlefield", "Cool, Cool Mountain"],
    "Chain Chomp": ["Bob-omb Battlefield"],
    "Whomp": ["Whomp's Fortress"],
    "Spindrift": ["Cool, Cool Mountain"],
    "Small Penguin": ["Cool, Cool Mountain"],
    "Mr. Blizzard": ["Cool, Cool Mountain"],
    "Big Boo": ["Menu"],  # the caged Boo of the castle courtyard, which appears with 12 stars
    "Toad": ["Menu"],
}

OTHER_CAPTURES: dict[str, list] = {
    "Bullet Bill": ["@WF: Chip Off Whomp's Block"],  # act 2 and later
    "Hoot": [("@WF: Chip Off Whomp's Block", "@WF: To the Top of the Fortress")],  # act 3 and later
    "Thwomp": ["WF: Tower"],
    "Snowman": [("@CCM: Slip Slidin' Away", "@CCM: Li'l Penguin Lost", "@CCM: Big Penguin Race",
                 "@CCM: Frosty Slide for 8 Red Coins")],  # act 5 only
    "Boo": ["Big Boo's Haunt"],
    "Scuttlebug": ["Big Boo's Haunt"],
    "Mad Piano": ["Big Boo's Haunt"],
    "Crazy Box": ["Shifting Sand Land"],
    "Mr. I": ["Lethal Lava Land"],
    "Swoop": ["Hazy Maze Cave"],
    "Snufit": ["Hazy Maze Cave", "Cavern of the Metal Cap"],
    "Monty Mole": ["TTM: Top"],
    "Dorrie": ["Hazy Maze Cave"],
    "Bully": ["Lethal Lava Land"],
    "Fly Guy": ["Shifting Sand Land"],
    "Pokey": ["Shifting Sand Land"],
    "Amp": ["Bowser in the Dark World"],
    "Grindel": ["SSL: Upper Pyramid"],
    "Fire Spitter": ["Shifting Sand Land"],
    "Cheep Cheep": ["Dire, Dire Docks"],
    "Sushi": ["Dire, Dire Docks"],
    "Moneybag": ["Snowman's Land"],
    "Skeeter": ["Wet-Dry World"],
    "Heave-Ho": ["WDW: Top"],
    "Chuckya": ["TTM: Top"],
    "Ukiki": ["TTM: Middle"],
    "Lakitu": ["THI: Large Top"],
    "Spiny": ["THI: Large Top"],
    "MIPS": ["Basement"],  # appears with the stars of the first MIPS star
}

CAPTURE_SPOTS: dict[str, list] = {**EASY_CAPTURES, **OTHER_CAPTURES}


def capture_location_name(capture: str) -> str:
    return f"Capturesanity: {capture}"


capture_location_table: dict[str, int] = {
    capture_location_name(capture): CAPTURE_LOCATION_BASE + OMM_CAPTURE_BITS[capture] for capture in CAPTURE_SPOTS
}


def create_capture_locations(multiworld, options, player):
    if not options.capture_sanity:
        return
    from .Locations import SM64Location  # imported here: Locations imports this module for its table
    region = multiworld.get_region("Menu", player)
    for name, code in capture_location_table.items():
        region.locations.append(SM64Location(player, name, code, region))


def set_capture_rules(multiworld, options, player, omm_items, star_costs):
    """omm_items: the randomized captures and OMM moves that a capture can ask for."""
    if not options.capture_sanity:
        return
    from ..generic.Rules import set_rule
    moves = []
    if options.enable_move_rando:
        moves = [move for move in options.move_rando_actions.value if move in action_item_data_table]
    stars_needed = {"Big Boo": 12, "MIPS": star_costs["MIPS1Cost"]}

    def reachable(state, spot):
        if spot.startswith("@"):
            return state.can_reach(spot[1:], "Location", player)
        return spot == "Menu" or state.can_reach(spot, "Region", player)

    for capture, spots in CAPTURE_SPOTS.items():
        items = [item for item in ("Cappy Throw", f"Capture {capture}") if item in omm_items]
        if capture in OTHER_CAPTURES:
            items += moves
        spots = [spot if isinstance(spot, tuple) else (spot,) for spot in spots]

        def rule(state, items=items, spots=spots, stars=stars_needed.get(capture, 0)):
            return (state.has_all(items, player) and state.has("Power Star", player, stars)
                    and any(all(reachable(state, spot) for spot in group) for group in spots))

        set_rule(multiworld.get_location(capture_location_name(capture), player), rule)
