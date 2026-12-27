"""Trap items. A share of the 1Up Mushrooms (the filler) is replaced by them; the game plays them out."""

# Names in the order of the game's trap numbers (item ID = base + 700 + number), with the option holding their weight
TRAPS: list[tuple[str, str]] = [
    ("Black and White Trap", "black_and_white_trap_weight"),
    ("Darkness Trap", "darkness_trap_weight"),
    ("Upside-Down Trap", "upside_down_trap_weight"),
    ("Horizontal Flip Trap", "horizontal_flip_trap_weight"),
    ("Rainbow Trap", "rainbow_trap_weight"),
    ("1-Health Trap", "one_health_trap_weight"),
    ("Lose Cappy Trap", "lose_cappy_trap_weight"),
    ("Runaway Coins Trap", "runaway_coins_trap_weight"),
]


def enabled(options, name: str) -> bool:
    return name.removesuffix(" Trap") in options.enabled_traps.value


def enabled_mask(options) -> int:
    """One bit per trap number, for the game."""
    return sum(1 << number for number, (name, _option) in enumerate(TRAPS) if enabled(options, name))


def pick_traps(options, random, filler: int) -> list[str]:
    """The traps that replace some of `filler` filler items."""
    weights = [getattr(options, option).value if enabled(options, name) else 0 for name, option in TRAPS]
    count = filler * options.trap_percentage.value // 100
    if count <= 0 or not any(weights):
        return []
    return random.choices([name for name, _option in TRAPS], weights, k=count)
