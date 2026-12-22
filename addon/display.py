"""Build the HTML for the consistency score widgets."""

import math
from typing import Final

THEMES: Final = {
    "green": {
        "fill": "#26933a",
        "soft": "#35b24b",
        "track": "#e0f8e4",
        "fill_dark": "#5bcd6f",
        "soft_dark": "#26933a",
        "track_dark": "#1b4c25",
    },
    "blue": {
        "fill": "#006acb",
        "soft": "#0a88ed",
        "track": "#dfeeff",
        "fill_dark": "#34a3fc",
        "soft_dark": "#006acb",
        "track_dark": "#0a3d70",
    },
}
RING_RADIUS: Final = 40
RING_CIRCUMFERENCE: Final = 2 * math.pi * RING_RADIUS

RING_CSS: Final = """
<style>
  .cs-ring-row { display: flex; align-items: center; justify-content: center; gap: 16px; margin-top: 16px; }
  .cs-ring { position: relative; width: 76px; height: 76px; }
  .cs-ring svg { display: block; transform: rotate(-90deg); }
  .cs-ring circle { fill: none; stroke-width: 14; }
  .cs-ring .cs-track { stroke: var(--cs-track); }
  .cs-ring .cs-fill { stroke: var(--cs-fill); stroke-linecap: round; }
  .cs-ring b { position: absolute; inset: 0; display: grid; place-items: center; font-size: 20px; }
  .cs-title { font-size: 17px; font-weight: 600; }
  .cs-line { opacity: 0.7; }
</style>
"""


def ring_html(score: float, theme: str) -> str:
    """Return the ring widget (mockup A2) for a score.

    Args:
        score: The consistency score, between 0 and 1.
        theme: Theme provided from user's config.

    Returns:
        The ring's CSS and HTML, ready to append to the home screen.
    """
    filled: float = score * RING_CIRCUMFERENCE

    # Setting the theme and updating the CSS, use green theme if invalid key
    colours: dict[str, str] = THEMES.get(theme, THEMES["green"])
    theme_css: str = f"""<style>
    .cs-ring-row {{ --cs-fill: {colours["fill"]}; --cs-track: {colours["track"]}; }}
    .nightMode .cs-ring-row {{ --cs-fill: {colours["fill_dark"]}; --cs-track: {colours["track_dark"]}; }}
</style>"""

    percent: int = round(score * 100)
    html: str = f"""<div class="cs-ring-row">
        <div class="cs-ring">
            <svg width="76" height="76" viewBox="0 0 100 100">
            <circle class="cs-track" cx="50" cy="50" r="{RING_RADIUS}"/>
            <circle class="cs-fill" cx="50" cy="50" r="{RING_RADIUS}" stroke-dasharray="{filled} {RING_CIRCUMFERENCE}"/>
            </svg>
            <b>{percent}</b>
        </div>
        <div>
            <div class="cs-title">Consistency</div>
            <div class="cs-line">Keep showing up</div>
        </div>
        </div>"""

    return RING_CSS + theme_css + html
