"""Bonus filler items: a share of the 1Up Mushrooms (the filler) is replaced by them; the game plays them out."""

# Names in the order of the game's numbers (item ID = base + 720 + number)
BONUS_FILLERS: list[str] = ["Health Refill"]

# Item of the check radar (check_radar: item), base + 724
CHECK_RADAR_ITEM: str = "Check Radar"


def pick_bonus_fillers(options, random, filler: int) -> list[str]:
    """The health refills that replace some of `filler` filler items."""
    percentage = options.health_refill_percentage.value
    if not percentage or filler <= 0:
        return []
    # At least one, so that a small seed does not round down to none
    return BONUS_FILLERS * min(filler, max(1, filler * percentage // 100))
