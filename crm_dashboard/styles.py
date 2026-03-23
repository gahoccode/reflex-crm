"""Shared style constants for the CRM Dashboard.

All visual styling references CSS variables defined in assets/dashboard.css.
No inline CSS — components use these dicts as style props.
"""

ACCENT_COLOR = "amber"
RADIUS = "large"
SIDEBAR_WIDTH = "16em"

SIDEBAR_STYLE: dict[str, str] = {
    "padding_x": "1em",
    "padding_y": "1.5em",
    "width": SIDEBAR_WIDTH,
    "height": "100vh",
    "position": "fixed",
    "left": "0",
    "top": "0",
    "z_index": "20",
    "background": "var(--bg-surface)",
    "border_right": "1px solid var(--border-subtle)",
}

CONTENT_STYLE: dict[str, str] = {
    "margin_left": SIDEBAR_WIDTH,
    "padding": "2em",
    "width": f"calc(100% - {SIDEBAR_WIDTH})",
    "min_height": "100vh",
    "background": "var(--bg-deep)",
}

STAT_CARD_STYLE: dict[str, str] = {
    "padding": "1.5em",
    "width": "100%",
}

CHART_CARD_STYLE: dict[str, str] = {
    "padding": "1.5em",
    "width": "100%",
    "height": "420px",
}

TABLE_CARD_STYLE: dict[str, str] = {
    "padding": "1.5em",
    "width": "100%",
}
