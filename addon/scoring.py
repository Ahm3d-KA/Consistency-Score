"""Stores all the mathematical calculations for the addon to work."""

from typing import Final

MAX_FORGIVEN_CREDIT: Final = 0.5


def day_credits(counts: list[int], target: int, base: float) -> list[float]:
    """Turn each day's card count into a day credit between 0 and 1.

    Args:
        counts: Cards reviewed on each day, oldest first, with 0 for missed days.
        target: Cards needed in a day for full credit. At least 1.
        base: Minimum credit for any active day, as a fraction (0.5 for 50%).

    Returns:
        One credit per day, in the same order as ``counts``.
    """
    credits: list[float] = []

    for i, count in enumerate(counts):
        if count > 0:
            value: float = base + (1 - base) * min(count / target, 1)
        # If active days before and after, then miss is forgiven and they get the minimum of base credits or MAX_FORGIVEN_CREDIT
        # The first day has no day before it; the last day has no day after it yet.
        elif i > 0 and i < len(counts) - 1 and counts[i + 1] > 0 and counts[i - 1] > 0:
            value = min(base, MAX_FORGIVEN_CREDIT)
        else:
            value = 0
        credits.append(value)

    return credits
