"""Consistency Score: a forgiving study-consistency score for Anki."""

from datetime import date
from typing import Any

from aqt import mw
from aqt.qt import QAction, qconnect
from aqt.utils import showInfo

from .history import daily_counts
from .scoring import PRESET_K, current_score


def show_score() -> None:
    """Show the collection's consistency score in a popup (temporary, until Part 4)."""
    config: dict[str, Any] | None = mw.addonManager.getConfig(__name__)
    if config is None:
        showInfo("Consistency Score: couldn't read config.json")
        return

    if mw.col is None:
        showInfo("Cannot read collection")
        return

    ignore_text: str | None = config.get("ignore_data_before")
    ignore_date: date | None = None
    if ignore_text:
        try:
            ignore_date = date.fromisoformat(ignore_text)
        except ValueError:
            ignore_date = None

    counts: list[int]
    today: int
    # None here means search the whole collection
    counts, today = daily_counts(mw.col, None, ignore_date)

    # base converted to be between 0 and 1
    base: float = config.get("base_credit", 50) / 100
    target: int = config.get("cards_target", 1)
    k: float = PRESET_K.get(config.get("harshness", "balanced"), PRESET_K["balanced"])

    score: float | None = current_score(counts, today, target, base, k)

    if score is None:
        showInfo("No history")
    else:
        showInfo(f"Consistency percentage: {round(score * 100)}%")


action = QAction("Consistency Score", mw)
qconnect(action.triggered, show_score)
mw.form.menuTools.addAction(action)
