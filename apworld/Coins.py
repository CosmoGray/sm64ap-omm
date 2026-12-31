"""Coinsanity: a share of the individual coins are locations.

The coin catalog (CoinChecks.py, CoinCheckData.py) and the access rules (CoinRules.py) come from Spicy Mycena 64 by
Alchav. Where its rules are not available, a coin asks for every randomized vanilla move, the caps and the cannon."""
import re

from .CoinChecks import coin_output_catalog, coin_output_region_name, select_individual_coin_outputs, CoinOutputKind
from .CoinRules import COIN_RULES
from .Items import action_item_data_table

# Every coin of the catalog: all of them were found in this game (the few that only appear when walked up to by hand)
CATALOG = tuple(coin_output_catalog)
coin_location_table: dict[str, int] = {output.location_name: output.location_id for output in CATALOG}

COIN_TYPES: dict[str, CoinOutputKind] = {
    "Yellow Coins": CoinOutputKind.YELLOW, "Red Coins": CoinOutputKind.RED, "Blue Coins": CoinOutputKind.BLUE,
}
ENEMY_COINS = "Enemy Coins"

# Course name of the catalog -> (region here, cannon prefix)
COURSES: dict[str, str] = {
    "Wing Mario Over the Rainbow": "Wing Mario over the Rainbow",
    "Vanish Cap Under the Moat": "Vanish Cap under the Moat",
}
CANNONS: dict[str, str] = {
    "Bob-omb Battlefield": "BoB", "Whomp's Fortress": "WF", "Jolly Roger Bay": "JRB", "Cool, Cool Mountain": "CCM",
    "Shifting Sand Land": "SSL", "Snowman's Land": "SL", "Wet-Dry World": "WDW", "Tall, Tall Mountain": "TTM",
    "Tiny-Huge Island": "THI", "Rainbow Ride": "RR",
}

# Areas of the catalog -> what reaching them takes here: a region, "@location" for the logic of a location, and
# whether every randomized move is needed on top
AREAS: dict[str, tuple[str, bool]] = {
    "Castle": ("Menu", False),
    "Big Boo's Haunt - Second Floor": ("@BBH: Seek the 8 Red Coins", False),
    "Big Boo's Haunt - Third Floor": ("BBH: Third Floor", False),
    "Bob-omb Battlefield - Island": ("BoB: Island", False),
    "Bowser in the Sky - Arrow Ride": ("BitS: Top", False),
    "Bowser in the Sky - Chuckya": ("BitS: Top", False),
    "Bowser in the Sky - Top": ("BitS: Top", False),
    "Bowser in the Fire Sea - Upper": ("BitFS: Upper", False),
    "Cool, Cool Mountain - Secret Slide": ("Cool, Cool Mountain", False),
    "Jolly Roger Bay - Upper": ("JRB: Upper", False),
    "Whomp's Fortress - Top": ("WF: Tower", False),
    "Wing Mario Over the Rainbow - Upper": ("Wing Mario over the Rainbow", True),
    "Lethal Lava Land - Volcano": ("LLL: Upper Volcano", True),
    "Lethal Lava Land - Elevator Tour": ("LLL: Upper Volcano", True),
    "Shifting Sand Land - Pyramid": ("Shifting Sand Land", True),
    "Shifting Sand Land - Upper Pyramid": ("SSL: Upper Pyramid", True),
    "Snowman's Land - Igloo": ("Snowman's Land", True),
    "Snowman's Land - Igloo Entrance": ("Snowman's Land", True),
    "Tall, Tall Mountain - Secret Slide": ("TTM: Top", True),
    "Tiny-Huge Island (Tiny)": ("Tiny-Huge Island (Tiny)", False),
    "Tiny-Huge Island (Huge)": ("Tiny-Huge Island (Huge)", False),
}


# Coins only OMM has: what has to be captured for them. A Horizontal Grindel has no capture item, only the throw
CAPTURE_SOURCES: dict[str, tuple[str, ...]] = {
    "wf_thwomps": ("Cappy Throw", "Capture Thwomp"),
    "ttc_thwomps": ("Cappy Throw", "Capture Thwomp"),
    "ssl_grindels": ("Cappy Throw", "Capture Grindel"),
    "ssl_horizontal_grindels": ("Cappy Throw",),
}


def coin_capture_items(outputs, randomized) -> list:
    """The randomized moves and captures that the coins of this seed ask for."""
    needed = {item for output in outputs for method in output.source_methods
              for item in CAPTURE_SOURCES.get(method, ())}
    return [name for name in randomized if name in needed]


def area_requirement(area: str) -> tuple[str, bool]:
    if area in AREAS:
        return AREAS[area]
    if area.startswith("Hazy Maze Cave"):
        return ("Hazy Maze Cave", True)
    if area.startswith("Tick Tock Clock"):
        return ("TTC: Top", True)
    if area.startswith("Wet-Dry World - Downtown"):
        return ("WDW: Downtown", True)
    if area.startswith("Wet-Dry World - Low"):
        return ("Wet-Dry World", True)
    if area.startswith("Wet-Dry World - "):
        return ("WDW: Top", True)
    if area.startswith("Tiny-Huge Island - Tiny"):
        return ("Tiny-Huge Island (Tiny)", True)
    if area.startswith("Tiny-Huge Island - "):
        return ("THI: Large Top", True)
    if area.startswith("Rainbow Ride - "):
        return ("RR: Cruiser", True)
    return (COURSES.get(area, area), False)


# The coins around the castle (the catalog's own rules are for another game's doors)
CASTLE_RULES = {
    "Castle|castle_lobby_coins": "",
    "Castle|castle_courtyard_boos": "STARS12",  # the Boos appear with 12 stars
    "Castle|castle_grounds_bridge_coins": "{Basement} & GP & WK & TJ/SF",  # drain the moat, then climb
}

MOVE_TOKENS = {
    "TJ": "Triple Jump", "LJ": "Long Jump", "BF": "Backflip", "SF": "Side Flip", "WK": "Wall Kick", "DV": "Dive",
    "GP": "Ground Pound", "KK": "Kick", "CL": "Climb", "LG": "Ledge Grab",
}
CAP_TOKENS = {"WC": "Wing Cap", "MC": "Metal Cap", "VC": "Vanish Cap"}


def parse_rule(expression: str, leaf):
    """Turns a rule into a function of the state. "|" is weaker than "&", which is weaker than "+" (items) and "/".
    leaf(token) gives the function of one token."""
    tokens = re.findall(r"\{\{[^}]*\}\}|\{[^}]*\}|[()|&+/]|[A-Za-z0-9_]+", expression)
    position = 0

    def peek():
        return tokens[position] if position < len(tokens) else None

    def binary(operator, lower, combine):
        def level():
            nonlocal position
            parts = [lower()]
            while peek() == operator:
                position += 1
                parts.append(lower())
            if len(parts) == 1:
                return parts[0]
            return lambda state, parts=parts: combine(part(state) for part in parts)
        return level

    def atom():
        nonlocal position
        token = tokens[position]
        position += 1
        if token != "(":
            return leaf(token)
        inner = either()
        position += 1  # ")"
        return inner

    both = binary("&", binary("+", binary("/", atom, any), all), all)
    either = binary("|", both, any)
    return either()


def select_coins(world) -> tuple:
    """The coins that are checks in this seed."""
    options = world.options
    if not options.coinsanity.value:
        return ()
    types = options.coin_check_types.value
    return select_individual_coin_outputs(
        options.coinsanity.value, world.random, CATALOG,
        allowed_kinds=frozenset(COIN_TYPES[name] for name in types if name in COIN_TYPES),
        allow_enemy_sources=ENEMY_COINS in types)


def create_coin_locations(multiworld, outputs, player):
    from .Locations import SM64Location  # imported here: Locations imports this module for its table
    for output in outputs:
        area = coin_output_region_name(output) or output.output_id.course_name
        region_name = area_requirement(area)[0]
        if region_name.startswith("@"):
            region_name = multiworld.get_location(region_name[1:], player).parent_region.name
        region = multiworld.get_region(region_name, player)
        region.locations.append(SM64Location(player, output.location_name, output.location_id, region))


def set_coin_rules(multiworld, options, player, outputs, capture_items=()):
    if not outputs:
        return
    from ..generic.Rules import set_rule
    randomized = set()
    if options.enable_move_rando:
        randomized = {move for move in options.move_rando_actions.value if move in action_item_data_table}
    cache: dict = {}

    def yes(state):
        return True

    def has_all(items):
        items = tuple(items)
        return (lambda state: state.has_all(items, player)) if items else yes

    def reach(spot):
        if spot.startswith("@"):
            return lambda state: state.can_reach(spot[1:], "Location", player)
        return lambda state: state.can_reach(spot, "Region", player)

    def method_rule(course: str, method: str):
        key = f"{course}|{method}"
        if key in cache:
            return cache[key]
        cannon = [f"Cannon Unlock {CANNONS[course]}"] if course in CANNONS else []
        expression = CASTLE_RULES.get(key, COIN_RULES.get(key))
        tricks_only = False
        if expression:
            def leaf(token):
                if token.startswith("{{"):
                    return yes
                if token.startswith("{"):
                    spot, every_move = area_requirement(token[1:-1])
                    reached, moves = reach(spot), has_all(randomized if every_move else ())
                    return lambda state: reached(state) and moves(state)
                if token.startswith("logic_") or token == "SELECTED_TRICK":
                    return lambda state: False
                if token in MOVE_TOKENS:
                    move = MOVE_TOKENS[token]
                    return has_all([move]) if move in randomized else yes
                if token in CAP_TOKENS:
                    return has_all([CAP_TOKENS[token]])
                if token == "CANN":
                    return has_all(cannon)
                if token == "STARS12":
                    return lambda state: state.has("Power Star", player, 12)
                return yes  # level objects, which are always there in this game

            # a rule made of tricks alone would never be true: use the cautious one instead
            words = [part.strip("() ") for part in expression.split("|")]
            tricks_only = all(part.startswith("logic_") for part in words if part)
        if method in CAPTURE_SOURCES:
            rule = has_all([item for item in CAPTURE_SOURCES[method] if item in capture_items])
        elif expression is None or tricks_only:
            rule = has_all(sorted(randomized) + cannon + list(CAP_TOKENS.values()))
        elif not expression:
            rule = yes
        else:
            rule = parse_rule(expression, leaf)
        cache[key] = rule
        return rule

    for output in outputs:
        course = output.output_id.course_name
        area = coin_output_region_name(output) or course
        spot, every_move = area_requirement(area)
        reached, moves = reach(spot), has_all(randomized if every_move else ())
        methods = [method_rule(course, method) for method in output.source_methods]

        def rule(state, reached=reached, moves=moves, methods=methods):
            return reached(state) and moves(state) and (not methods or any(method(state) for method in methods))

        set_rule(multiworld.get_location(output.location_name, player), rule)
