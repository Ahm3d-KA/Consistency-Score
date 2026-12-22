"""Build the HTML for the consistency score widgets."""

import math
from typing import Final

THEMES: Final = {
    "green": {
        "fill": "#26933a",
        "soft": "#c2f0c9",
        "track": "#e0f8e4",
        "fill_dark": "#5bcd6f",
        "soft_dark": "#1f5c2b",
        "track_dark": "#1b4c25",
    },
    "blue": {
        "fill": "#006acb",
        "soft": "#b9ddfe",
        "track": "#dfeeff",
        "fill_dark": "#34a3fc",
        "soft_dark": "#054887",
        "track_dark": "#0a3d70",
    },
}
RING_RADIUS: Final = 40
RING_SIZE: Final = 91
RING_CIRCUMFERENCE: Final = 2 * math.pi * RING_RADIUS

RING_CSS: Final = """
<style>
  .cs-ring-row { display: flex; align-items: center; justify-content: center; gap: 16px; margin-top: 16px; }
  .cs-ring { position: relative; width: var(--cs-size); height: var(--cs-size); }
  .cs-ring svg { display: block; transform: rotate(-90deg); }
  .cs-ring circle { fill: none; stroke-width: 14; }
  .cs-ring .cs-track { stroke: var(--cs-track); }
  .cs-ring .cs-fill { stroke: var(--cs-fill); stroke-linecap: round; }
  .cs-hidden .cs-fill { stroke: var(--cs-soft); }
  .cs-ring b { position: absolute; inset: 0; display: grid; place-items: center; font-size: 20px; }
  .cs-hidden b { font-size: 11.5px; line-height: 1.15; text-align: center; }
  .cs-hidden svg { filter: blur(2px); }
</style>
"""


def ring_html(score: float, theme: str, message: str | None) -> str:
    """Return the ring widget (mockup A2) for a score.

    Args:
        score: The consistency score, between 0 and 1.
        theme: Theme provided from user's config.
        message: Blurs ring and hides score if there is a message

    Returns:
        The ring's CSS and HTML, ready to append to the home screen.
    """
    filled: float = (
        score * RING_CIRCUMFERENCE if message is None else RING_CIRCUMFERENCE
    )

    # Setting the theme and updating the CSS, use green theme if invalid key
    colours: dict[str, str] = THEMES.get(theme, THEMES["green"])
    theme_css: str = f"""<style>
    .cs-ring-row {{ --cs-size: {RING_SIZE}px; --cs-fill: {colours["fill"]}; --cs-track: {colours["track"]}; --cs-soft: {colours["soft"]}; }}
    .nightMode .cs-ring-row {{ --cs-fill: {colours["fill_dark"]}; --cs-track: {colours["track_dark"]}; --cs-soft: {colours["soft_dark"]}; }}
</style>"""

    # Blur ring if there is a message to display
    hidden_class: str = " cs-hidden" if message is not None else ""

    percent: int = round(score * 100)
    html: str = f"""<div class="cs-ring-row{hidden_class}">
        <div class="cs-ring">
            <svg width="{RING_SIZE}" height="{RING_SIZE}" viewBox="0 0 100 100">
            <circle class="cs-track" cx="50" cy="50" r="{RING_RADIUS}"/>
            <circle class="cs-fill" cx="50" cy="50" r="{RING_RADIUS}" stroke-dasharray="{filled} {RING_CIRCUMFERENCE}"/>
            </svg>
            <b>{percent if message is None else message}</b>
        </div>
        </div>"""

    return RING_CSS + theme_css + html
