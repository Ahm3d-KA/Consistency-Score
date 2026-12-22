"""Consistency Score: a forgiving study-consistency score for Anki."""

from collections.abc import Callable
from datetime import date
from typing import Any

from aqt import gui_hooks, mw
from aqt.deckbrowser import DeckBrowser, DeckBrowserContent
from aqt.qt import QAction, qconnect
from aqt.utils import showInfo

from .display import bar_html, pill_html, ring_html
from .history import daily_counts
from .scoring import PRESET_K, current_score


def compute_score() -> float | None:
    """Computes consistency score for the collection."""
    config: dict[str, Any] | None = mw.addonManager.getConfig(__name__)

    if config is None:
        return None

    if mw.col is None:
        return None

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

    return current_score(counts, today, target, base, k)


def show_score() -> None:
    """Show the collection's consistency score in a popup (temporary, until Part 4)."""
    score: float | None = compute_score()

    if score is None:
        showInfo("No history")
    else:
        showInfo(f"Consistency percentage: {round(score * 100)}%")


def score_widget(config: dict[str, Any], score: float | None) -> str:
    """Return the HTML for the chosen display style and score.

    Args:
        config: The add-on's settings, for the style, colour theme and preset.
        score: The consistency score between 0 and 1, or None if there is no
            history yet.

    Returns:
        The widget's CSS and HTML, ready to append to a screen.
    """
    theme: str = config.get("colour_theme", "green")
    widgets: dict[str, Callable[[float, str, str | None], str]] = {
        "ring": ring_html,
        "pill": pill_html,
        "bar": bar_html,
    }
    widget: Callable[[float, str, str | None], str] = widgets.get(
        config.get("style", "ring"), ring_html
    )

    if score is None:
        return widget(0, theme, "Get<br>started")
    if score < 0.5 and config.get("harshness", "balanced") != "strict":
        return widget(score, theme, "Keep<br>going")
    return widget(score, theme, None)


def on_home_render(deck_browser: DeckBrowser, content: DeckBrowserContent) -> None:
    """Render consistency score graph on home page."""
    # If user sets show ring to false in settings it should not appear
    config: dict[str, Any] | None = mw.addonManager.getConfig(__name__)
    if config is None or not config.get("show_on", {}).get("main", True):
        return

    content.stats += score_widget(config, compute_score())


gui_hooks.deck_browser_will_render_content.append(on_home_render)

action = QAction("Consistency Score", mw)
qconnect(action.triggered, show_score)
mw.form.menuTools.addAction(action)
