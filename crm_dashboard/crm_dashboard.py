"""CRM Sales Dashboard — main application entry point.

Assembles all components into the page layout with the
Obsidian Terminal design system (dark OLED + glassmorphism + amber accents).
"""

import reflex as rx

from crm_dashboard.components import sidebar, stats_row, charts_grid, deals_table
from crm_dashboard.styles import ACCENT_COLOR, RADIUS, CONTENT_STYLE


GOOGLE_FONTS_URL = (
    "https://fonts.googleapis.com/css2?"
    "family=Syne:wght@600;700;800&"
    "family=Fira+Code:wght@400;500;600&"
    "display=swap"
)


def header() -> rx.Component:
    """Render the dashboard header with title, date, and color mode toggle."""
    return rx.hstack(
        rx.vstack(
            rx.text(
                "Sales Dashboard",
                class_name="heading-display",
                font_size="1.75rem",
                color="var(--text-primary)",
            ),
            rx.text(
                "Overview of your CRM performance",
                size="2",
                class_name="text-mono text-muted",
            ),
            spacing="1",
        ),
        rx.spacer(),
        rx.hstack(
            rx.text(
                "Feb 21, 2026",
                size="2",
                class_name="text-mono text-muted",
            ),
            rx.color_mode.button(size="2"),
            align="center",
            spacing="3",
        ),
        width="100%",
        align="center",
        padding_bottom="1em",
    )


@rx.page(route="/", title="APEX CRM — Sales Dashboard")
def index() -> rx.Component:
    """Render the main dashboard page with sidebar and content area."""
    return rx.box(
        sidebar(),
        rx.box(
            rx.vstack(
                header(),
                stats_row(),
                charts_grid(),
                deals_table(),
                spacing="5",
                width="100%",
                position="relative",
                z_index="1",
            ),
            class_name="grain-overlay",
            **CONTENT_STYLE,
        ),
    )


app = rx.App(
    stylesheets=[
        "/dashboard.css",
        GOOGLE_FONTS_URL,
    ],
    theme=rx.theme(
        appearance="dark",
        accent_color=ACCENT_COLOR,
        radius=RADIUS,
    ),
)
