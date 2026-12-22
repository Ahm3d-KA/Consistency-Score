"""Stores all the mathematical calculations for the addon to work."""

from typing import Final

MAX_FORGIVEN_CREDIT: Final = 0.5
BOOTSTRAP_DAYS: Final = 30
PRESET_K: Final = {"gentle": 0.05, "balanced": 0.10, "responsive": 0.20}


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


def daily_scores(credits: list[float], k: float) -> list[float]:
    """Turn day credits into a consistency score for every day.

    Days up to ``BOOTSTRAP_DAYS`` score the average credit so far. After
    that, each day's score is ``k * credit + (1 - k) * previous score``.

    Args:
        credits: Day credits from ``day_credits``, oldest first.
        k: Smoothing weight from ``PRESET_K``. Larger values make old days
            fade faster.

    Returns:
        One score between 0 and 1 per day, in the same order as ``credits``.
    """
    scores: list[float] = []
    total: float = 0

    for i, credit in enumerate(credits):
        if i < BOOTSTRAP_DAYS:
            total += credit
            score = total / (i + 1)
        else:
            score = k * credit + (1 - k) * scores[-1]
        scores.append(score)

    return scores


def current_score(
    counts: list[int], today: int, target: int, base: float, k: float
) -> float | None:
    """Return the score to display, without letting today lower it.

    The score is computed up to yesterday and, if any cards were reviewed
    today, again with today included. The higher of the two is returned.

    Args:
        counts: Cards reviewed on each completed day, oldest first. Excludes
            today.
        today: Cards reviewed so far today.
        target: Cards needed in a day for full credit. At least 1.
        base: Minimum credit for any active day, as a fraction.
        k: Smoothing weight from ``PRESET_K``.

    Returns:
        The score between 0 and 1, or ``None`` if there are no reviews at all.
    """
    if not counts and today == 0:
        return None

    if not counts:
        credits: list[float] = day_credits([today], target, base)
        return daily_scores(credits, k)[-1]

    credits = day_credits(counts, target, base)
    yesterday_score: float = daily_scores(credits, k)[-1]

    if today == 0:
        return yesterday_score

    new_count: list[int] = counts + [today]
    credits = day_credits(new_count, target, base)
    scores: list[float] = daily_scores(credits, k)
    return max(scores[-1], yesterday_score)
