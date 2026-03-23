"""Deals table component with stage badges."""

import reflex as rx

from crm_dashboard.state import CRMState
from crm_dashboard.styles import TABLE_CARD_STYLE


def stage_badge(stage: rx.Var[str]) -> rx.Component:
    """Render a colored pill badge for a deal stage.

    Args:
        stage: The pipeline stage string.

    Returns:
        A styled span with color class mapped to the stage.
    """
    badge_class = rx.match(
        stage,
        ("Closed Won", "stage-badge badge-won"),
        ("Closed Lost", "stage-badge badge-lost"),
        ("Lead", "stage-badge badge-lead"),
        ("Qualified", "stage-badge badge-qualified"),
        ("Proposal", "stage-badge badge-proposal"),
        ("Negotiation", "stage-badge badge-negotiation"),
        "stage-badge badge-lead",
    )
    return rx.el.span(stage, class_name=badge_class)


def deal_row(deal: rx.Var[dict[str, object]]) -> rx.Component:
    """Render a single table row for a deal.

    Args:
        deal: A dict with keys: name, company, value, value_display, stage, date, rep.

    Returns:
        A table row with 6 cells.
    """
    return rx.table.row(
        rx.table.cell(
            rx.text(deal["name"], size="2", weight="medium"),
        ),
        rx.table.cell(
            rx.text(deal["company"], size="2", class_name="text-muted"),
        ),
        rx.table.cell(
            rx.text(
                deal["value_display"],
                size="2",
                weight="medium",
                class_name="text-mono",
                color="var(--text-primary)",
            ),
        ),
        rx.table.cell(stage_badge(deal["stage"])),
        rx.table.cell(
            rx.text(deal["date"], size="2", class_name="text-mono text-muted"),
        ),
        rx.table.cell(
            rx.text(deal["rep"], size="2"),
        ),
    )


def deals_table() -> rx.Component:
    """Render the recent deals table with header and dynamic rows."""
    return rx.box(
        rx.vstack(
            rx.text("Recent Deals", class_name="heading-section"),
            rx.table.root(
                rx.table.header(
                    rx.table.row(
                        rx.table.column_header_cell(
                            rx.text("Deal", class_name="table-header-cell"),
                        ),
                        rx.table.column_header_cell(
                            rx.text("Company", class_name="table-header-cell"),
                        ),
                        rx.table.column_header_cell(
                            rx.text("Value", class_name="table-header-cell"),
                        ),
                        rx.table.column_header_cell(
                            rx.text("Stage", class_name="table-header-cell"),
                        ),
                        rx.table.column_header_cell(
                            rx.text("Date", class_name="table-header-cell"),
                        ),
                        rx.table.column_header_cell(
                            rx.text("Rep", class_name="table-header-cell"),
                        ),
                    ),
                ),
                rx.table.body(
                    rx.foreach(CRMState.recent_deals, deal_row),
                ),
                width="100%",
                size="2",
            ),
            **TABLE_CARD_STYLE,
        ),
        class_name="glass-card animate-in stagger-5",
    )
