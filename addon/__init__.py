"""Consistency Score: a forgiving study-consistency score for Anki."""

from collections.abc import Callable
from datetime import date
from typing import Any

from anki.decks import DeckId
from aqt import gui_hooks, mw
from aqt.deckbrowser import DeckBrowser, DeckBrowserContent
from aqt.overview import Overview, OverviewContent
from aqt.qt import QAction, qconnect
from aqt.utils import showInfo

from .display import bar_html, pill_html, ring_html
from .history import daily_counts
from .scoring import PRESETS, Preset, current_score


def get_preset(config: dict[str, Any]) -> Preset:
    """Return the configured harshness preset, falling back to Balanced."""
    return PRESETS.get(config.get("harshness", "balanced"), PRESETS["balanced"])


def compute_score(deck_id: DeckId | None) -> float | None:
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
    counts, today = daily_counts(mw.col, deck_id, ignore_date)

    # base converted to be between 0 and 1
    base: float = config.get("base_credit", 50) / 100
    target: int = config.get("cards_target", 1)
    preset: Preset = get_preset(config)

    return current_score(counts, today, target, base, preset)


def show_score() -> None:
    """Show the collection's consistency score in a popup (temporary, until Part 4)."""
    score: float | None = compute_score(None)

    if score is None:
        showInfo("No history")
    else:
        showInfo(f"Consistency percentage: {round(score * 100)}%")


def score_widget(config: dict[str, Any], score: float | None) -> str:
    """Return the HTML for the chosen display style and score.

    Args:
        config: The add-on's settings, for the style, colour theme and whether
            to hide low scores (``hide_low_score``).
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
    if score < 0.5 and config.get("hide_low_score") is True:
        return widget(score, theme, "Keep<br>going")
    return widget(score, theme, None)


def on_home_render(deck_browser: DeckBrowser, content: DeckBrowserContent) -> None:
    """Render consistency score graph on home page."""
    # If user sets show ring to false in settings it should not appear
    config: dict[str, Any] | None = mw.addonManager.getConfig(__name__)
    if config is None or not config.get("show_on", {}).get("main", True):
        return

    content.stats += score_widget(config, compute_score(None))


def on_deck_render(overview: Overview, content: OverviewContent) -> None:
    """Render the consistency score for the current deck on its screen."""
    config: dict[str, Any] | None = mw.addonManager.getConfig(__name__)
    if (
        config is None
        or mw.col is None
        or not config.get("show_on", {}).get("deck", True)
    ):
        return

    deck_id: DeckId = mw.col.decks.get_current_id()
    content.table += score_widget(config, compute_score(deck_id))


gui_hooks.deck_browser_will_render_content.append(on_home_render)
gui_hooks.overview_will_render_content.append(on_deck_render)

action = QAction("Consistency Score", mw)
qconnect(action.triggered, show_score)
mw.form.menuTools.addAction(action)
