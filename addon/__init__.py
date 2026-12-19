"""Consistency Score: a forgiving study-consistency score for Anki."""

from aqt import mw
from aqt.qt import QAction, qconnect
from aqt.utils import showInfo


def show_settings() -> None:
    """Show the current harshness preset in a popup (temporary, until Step 11)."""
    config = mw.addonManager.getConfig(__name__)
    if config is None:
        showInfo("Consistency Score: couldn't read config.json")
        return
    harshness = config.get("harshness", "balanced")
    showInfo(f"Harshness preset: {harshness}")


action = QAction("Consistency Score", mw)
qconnect(action.triggered, show_settings)
mw.form.menuTools.addAction(action)
