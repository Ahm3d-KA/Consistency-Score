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

PILL_SIZE: Final = 28
PILL_CSS: Final = """
<style>
  .cs-pill-row { display: flex; justify-content: center; margin-top: 16px; }
  .cs-pill { display: inline-flex; align-items: center; gap: 10px; padding: 7px 18px 7px 8px;
             border-radius: 999px; background: #ffffff; color: #0a0a0a;
             box-shadow: 0 1px 2px rgba(0, 0, 0, 0.06), 0 4px 14px rgba(0, 0, 0, 0.08);
             font-variant-numeric: tabular-nums; }
  .nightMode .cs-pill { background: #1f1f1f; color: #fafafa;
                        border: 1px solid rgba(255, 255, 255, 0.08);
                        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.3); }
  .cs-pill svg { display: block; transform: rotate(-90deg); flex: none; }
  .cs-pill circle { fill: none; stroke-width: 11; }
  .cs-pill .cs-track { stroke: var(--cs-track); }
  .cs-pill .cs-fill { stroke: var(--cs-fill); stroke-linecap: round; }
  .cs-hidden .cs-pill .cs-fill { stroke: var(--cs-soft); }
  .cs-pill-pct { font-size: 21px; font-weight: 600; }
  .cs-pill-msg { font-size: 15px; font-weight: 600; }
  .cs-hidden .cs-pill svg { filter: blur(0.6px); }
</style>
"""

BAR_CSS: Final = """
<style>
  .cs-bar-row { display: flex; justify-content: center; margin-top: 16px; }
  .cs-bar-row .cs-pill { padding: 8px 16px; }
  .cs-bar-track { position: relative; width: 160px; height: 10px; border-radius: 999px;
                  overflow: hidden; background: var(--cs-track); }
  .cs-bar-fill { position: absolute; inset: 0 auto 0 0; border-radius: 999px; background: var(--cs-fill); }
  .cs-hidden .cs-bar-fill { background: var(--cs-soft); filter: blur(1px); }
</style>
"""


def pill_html(score: float, theme: str, message: str | None) -> str:
    """Return the pill widget for a score.

    Args:
        score: The consistency score, between 0 and 1.
        theme: Theme provided from user's config.
        message: Blurs ring and hides score if there is a message

    Returns:
        The pill's CSS and HTML, ready to append to the home screen.
    """
    filled: float = (
        score * RING_CIRCUMFERENCE if message is None else RING_CIRCUMFERENCE
    )

    # Setting the theme and updating the CSS, use green theme if invalid key
    colours: dict[str, str] = THEMES.get(theme, THEMES["green"])
    theme_css: str = f"""<style>
    .cs-pill-row {{ --cs-fill: {colours["fill"]}; --cs-track: {colours["track"]}; --cs-soft: {colours["soft"]}; }}
    .nightMode .cs-pill-row {{ --cs-fill: {colours["fill_dark"]}; --cs-track: {colours["track_dark"]}; --cs-soft: {colours["soft_dark"]}; }}
</style>"""

    # Blur ring if there is a message to display
    hidden_class: str = " cs-hidden" if message is not None else ""
    percent: int = round(score * 100)
    label: str = (
        f'<span class="cs-pill-pct">{percent}%</span>'
        if message is None
        else f'<span class="cs-pill-msg">{message.replace("<br>", " ")}</span>'
    )
    html: str = f"""<div class="cs-pill-row{hidden_class}"><span class="cs-pill">
            <svg width="{PILL_SIZE}" height="{PILL_SIZE}" viewBox="0 0 100 100">
            <circle class="cs-track" cx="50" cy="50" r="{RING_RADIUS}"/>
            <circle class="cs-fill" cx="50" cy="50" r="{RING_RADIUS}" stroke-dasharray="{filled} {RING_CIRCUMFERENCE}"/>
            </svg>
            {label}
        </span></div>"""

    return PILL_CSS + theme_css + html


def bar_html(score: float, theme: str, message: str | None) -> str:
    """Return the bar widget (mockup B2) for a score.

    The bar sits inside the same capsule as the pill.

    Args:
        score: The consistency score, between 0 and 1.
        theme: Theme provided from user's config.
        message: Fills the bar softly and hides the score if there is a message.

    Returns:
        The bar's CSS and HTML, ready to append to the home screen.
    """
    width: float = 100 if message is not None else score * 100

    # Light shades by default, dark shades in night mode, like the ring and pill
    colours: dict[str, str] = THEMES.get(theme, THEMES["green"])
    theme_css: str = f"""<style>
    .cs-bar-row {{ --cs-fill: {colours["fill"]}; --cs-track: {colours["track"]}; --cs-soft: {colours["soft"]}; }}
    .nightMode .cs-bar-row {{ --cs-fill: {colours["fill_dark"]}; --cs-track: {colours["track_dark"]}; --cs-soft: {colours["soft_dark"]}; }}
</style>"""

    hidden_class: str = " cs-hidden" if message is not None else ""
    label: str = (
        f'<span class="cs-pill-pct">{round(score * 100)}%</span>'
        if message is None
        else f'<span class="cs-pill-msg">{message.replace("<br>", " ")}</span>'
    )
    html: str = f"""<div class="cs-bar-row{hidden_class}"><span class="cs-pill">
        <span class="cs-bar-track"><span class="cs-bar-fill" style="width: {width}%"></span></span>
        {label}
    </span></div>"""

    return PILL_CSS + BAR_CSS + theme_css + html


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
