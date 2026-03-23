"""KPI stat card components with glass-card styling."""

from typing import Union

import reflex as rx

from crm_dashboard.state import CRMState
from crm_dashboard.styles import STAT_CARD_STYLE


def stat_card(
    title: str,
    value: Union[rx.Var[str], rx.Var[int]],
    icon: str,
    trend: str,
    trend_color: str,
    stagger: int,
) -> rx.Component:
    """Render a single glass-effect KPI stat card.

    Args:
        title: Label for the metric.
        value: Reactive state var with the metric value.
        icon: Lucide icon name.
        trend: Trend text (e.g., "+12.5% from last month").
        trend_color: CSS class for trend direction ("trend-up" or "trend-down").
        stagger: Stagger animation index (1-8).

    Returns:
        A glass card with icon, title, value, and trend indicator.
    """
    arrow = rx.cond(
        trend_color == "trend-up",
        rx.icon("trending-up", size=14),
        rx.icon("trending-down", size=14),
    )

    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(title, class_name="stat-label"),
                rx.spacer(),
                rx.icon(
                    icon,
                    size=20,
                    color="var(--accent-amber)",
                ),
                width="100%",
                align="center",
            ),
            rx.text(value, class_name="stat-value"),
            rx.hstack(
                arrow,
                rx.text(
                    trend,
                    font_size="0.75rem",
                    class_name="text-mono",
                ),
                align="center",
                spacing="1",
                class_name=trend_color,
            ),
            spacing="3",
            **STAT_CARD_STYLE,
        ),
        class_name=f"glass-card animate-in stagger-{stagger}",
    )


def stats_row() -> rx.Component:
    """Render the row of 4 KPI stat cards in a responsive grid."""
    return rx.grid(
        stat_card(
            title="Total Revenue",
            value=CRMState.total_revenue,
            icon="dollar-sign",
            trend="+12.5% from last month",
            trend_color="trend-up",
            stagger=1,
        ),
        stat_card(
            title="Deals Closed",
            value=CRMState.deals_closed,
            icon="circle-check",
            trend="+3 from last month",
            trend_color="trend-up",
            stagger=2,
        ),
        stat_card(
            title="Conversion Rate",
            value=CRMState.conversion_rate,
            icon="percent",
            trend="+2.1% from last month",
            trend_color="trend-up",
            stagger=3,
        ),
        stat_card(
            title="Avg Deal Size",
            value=CRMState.avg_deal_size,
            icon="receipt",
            trend="-5.3% from last month",
            trend_color="trend-down",
            stagger=4,
        ),
        grid_template_columns=[
            "1fr",
            "repeat(2, 1fr)",
            "repeat(2, 1fr)",
            "repeat(4, 1fr)",
        ],
        gap="1rem",
        width="100%",
    )
