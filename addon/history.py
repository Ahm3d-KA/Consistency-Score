"""Read daily review counts from Anki's review log."""

from datetime import date, datetime, time
from typing import Final

from anki.collection import Collection
from anki.consts import REVLOG_CRAM, REVLOG_LRN, REVLOG_RELRN, REVLOG_REV
from anki.dbproxy import Row
from anki.decks import DeckId
from anki.utils import ids2str

COUNTED_TYPES: Final = (REVLOG_LRN, REVLOG_REV, REVLOG_RELRN, REVLOG_CRAM)


def daily_counts(
    col: Collection, deck_id: DeckId | None, ignore_before: date | None
) -> tuple[list[int], int]:
    """Count reviews per Anki day, split into completed days and today.

    Days start at Anki's "next day starts at" time, so a 1 am review counts
    toward the previous day. Only reviews whose type is in ``COUNTED_TYPES``
    are counted.

    Args:
        col: The open collection.
        deck_id: Count only this deck and its subdecks, or ``None`` for the
            whole collection (including reviews of deleted cards).
        ignore_before: Ignore reviews before this date, or ``None`` to use all
            history.

    Returns:
        A pair ``(counts, today)``. ``counts`` has one entry per completed day,
        oldest first, from the first counted review up to yesterday, with 0
        for missed days. ``today`` is the number of reviews so far today.
    """
    if not col.db:
        raise RuntimeError("collection is closed")

    # Work out how many days ago each review was (0 = today).
    # Days are counted back from when Anki's next day starts, not from
    # midnight, so a review at 1 am still counts as the day before.
    start_ms: int = 0
    if ignore_before is not None:
        # Start at Anki's "next day starts at" hour on that date, so the first
        # day of history is a whole Anki day.
        rollover_hour: int = col.get_config("rollover", 4)
        day_start: datetime = datetime.combine(ignore_before, time(rollover_hour))
        start_ms = int(day_start.timestamp() * 1000)

    deck_join: str = ""
    deck_filter: str = ""
    if deck_id is not None:
        deck_ids: str = ids2str(col.decks.deck_and_child_ids(deck_id))
        deck_join = "JOIN cards ON cards.id = revlog.cid"
        deck_filter = f"AND (cards.did IN {deck_ids} OR cards.odid IN {deck_ids})"

    rows: list[Row] = col.db.all(
        f"SELECT (? - revlog.id / 1000 - 1) / 86400 AS days_ago, COUNT(*) "
        f"FROM revlog {deck_join} "
        f"WHERE revlog.type IN {ids2str(COUNTED_TYPES)} AND revlog.id >= ? "
        f"{deck_filter} GROUP BY days_ago",
        col.sched.day_cutoff,
        start_ms,
    )

    by_day: dict[int, int] = {days_ago: count for days_ago, count in rows}

    if not by_day:
        return [], 0

    today: int = by_day.get(0, 0)
    oldest: int = max(by_day)
    counts: list[int] = [by_day.get(day, 0) for day in range(oldest, 0, -1)]
    return counts, today
