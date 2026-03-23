"""Chart components for the CRM Dashboard with amber-themed palette."""

import reflex as rx

from crm_dashboard.state import CRMState
from crm_dashboard.styles import CHART_CARD_STYLE

# Chart palette colors
AMBER = "#d4a853"
GRAY_MUTED = "#3a3a44"
EMERALD = "#34d399"


def monthly_revenue_chart() -> rx.Component:
    """Bar chart: monthly revenue vs target over 12 months.

    X-axis shows Jan through Dec (12 months).
    """
    return rx.box(
        rx.vstack(
            rx.text("Monthly Revenue", class_name="heading-section"),
            rx.recharts.bar_chart(
                rx.recharts.bar(
                    data_key="revenue",
                    fill=AMBER,
                    radius=[4, 4, 0, 0],
                ),
                rx.recharts.bar(
                    data_key="target",
                    fill=GRAY_MUTED,
                    radius=[4, 4, 0, 0],
                ),
                rx.recharts.x_axis(
                    data_key="month",
                    tick_line=False,
                    axis_line=False,
                ),
                rx.recharts.y_axis(
                    tick_line=False,
                    axis_line=False,
                ),
                rx.recharts.cartesian_grid(
                    stroke_dasharray="3 3",
                    vertical=False,
                ),
                rx.recharts.legend(),
                rx.recharts.graphing_tooltip(),
                data=CRMState.monthly_revenue,
                width="100%",
                height=300,
            ),
            **CHART_CARD_STYLE,
        ),
        class_name="glass-card animate-in stagger-5",
    )


def sales_trend_chart() -> rx.Component:
    """Line chart: daily sales trend.

    X-axis shows last 30 days (MM/DD format).
    """
    return rx.box(
        rx.vstack(
            rx.text("Sales Trend (30 Days)", class_name="heading-section"),
            rx.recharts.line_chart(
                rx.recharts.line(
                    data_key="sales",
                    stroke=AMBER,
                    type_="monotone",
                    stroke_width=2,
                    dot=False,
                ),
                rx.recharts.line(
                    data_key="leads",
                    stroke=EMERALD,
                    type_="monotone",
                    stroke_width=2,
                    dot=False,
                ),
                rx.recharts.x_axis(
                    data_key="date",
                    tick_line=False,
                    axis_line=False,
                ),
                rx.recharts.y_axis(
                    tick_line=False,
                    axis_line=False,
                ),
                rx.recharts.cartesian_grid(
                    stroke_dasharray="3 3",
                    vertical=False,
                ),
                rx.recharts.legend(),
                rx.recharts.graphing_tooltip(),
                data=CRMState.sales_trend,
                width="100%",
                height=300,
            ),
            **CHART_CARD_STYLE,
        ),
        class_name="glass-card animate-in stagger-6",
    )


def revenue_by_source_chart() -> rx.Component:
    """Pie chart: revenue breakdown by source.

    Only the most recent period is visualised.
    """
    return rx.box(
        rx.vstack(
            rx.text("Revenue by Source", class_name="heading-section"),
            rx.recharts.pie_chart(
                rx.recharts.pie(
                    data=CRMState.revenue_by_source,
                    data_key="value",
                    name_key="name",
                    cx="50%",
                    cy="50%",
                    outer_radius="80%",
                    inner_radius="50%",
                    fill=AMBER,
                    padding_angle=2,
                    label=True,
                ),
                rx.recharts.legend(),
                rx.recharts.graphing_tooltip(),
                width="100%",
                height=300,
            ),
            **CHART_CARD_STYLE,
        ),
        class_name="glass-card animate-in stagger-7",
    )


def pipeline_value_chart() -> rx.Component:
    """Area chart: pipeline value by stage.

    X-axis shows pipeline stages from Lead to Closed Won.
    """
    return rx.box(
        rx.vstack(
            rx.text("Pipeline Value", class_name="heading-section"),
            rx.recharts.area_chart(
                rx.recharts.area(
                    data_key="value",
                    stroke=AMBER,
                    fill="rgba(212, 168, 83, 0.2)",
                    type_="monotone",
                    stroke_width=2,
                ),
                rx.recharts.x_axis(
                    data_key="stage",
                    tick_line=False,
                    axis_line=False,
                ),
                rx.recharts.y_axis(
                    tick_line=False,
                    axis_line=False,
                ),
                rx.recharts.cartesian_grid(
                    stroke_dasharray="3 3",
                    vertical=False,
                ),
                rx.recharts.graphing_tooltip(),
                data=CRMState.pipeline_data,
                width="100%",
                height=300,
            ),
            **CHART_CARD_STYLE,
        ),
        class_name="glass-card animate-in stagger-8",
    )


def charts_grid() -> rx.Component:
    """Render the 2x2 chart grid with section heading."""
    return rx.vstack(
        rx.text(
            "Performance Analytics",
            class_name="heading-display",
            font_size="1.25rem",
            color="var(--text-primary)",
        ),
        rx.grid(
            monthly_revenue_chart(),
            sales_trend_chart(),
            revenue_by_source_chart(),
            pipeline_value_chart(),
            grid_template_columns=[
                "1fr",
                "1fr",
                "repeat(2, 1fr)",
            ],
            gap="1rem",
            width="100%",
        ),
        spacing="3",
        width="100%",
    )
