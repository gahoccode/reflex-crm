"""Sidebar navigation component with amber active indicator."""

import reflex as rx

from crm_dashboard.state import CRMState
from crm_dashboard.styles import SIDEBAR_STYLE


def sidebar_item(text: str, icon: str, href: str) -> rx.Component:
    """Render a single sidebar navigation item.

    Args:
        text: Display label for the nav item.
        icon: Lucide icon name.
        href: Navigation target URL.

    Returns:
        A styled link with icon and text, amber highlight when active.
    """
    return rx.link(
        rx.hstack(
            rx.icon(icon, size=18),
            rx.text(text),
            class_name=rx.cond(
                CRMState.active_page == text,
                "sidebar-item sidebar-active",
                "sidebar-item",
            ),
            width="100%",
        ),
        href=href,
        underline="none",
        width="100%",
        on_click=CRMState.set_active_page(text),
    )


def sidebar_items() -> rx.Component:
    """Render the full list of sidebar navigation items."""
    return rx.vstack(
        sidebar_item("Dashboard", "layout-dashboard", "/"),
        sidebar_item("Deals", "handshake", "/"),
        sidebar_item("Contacts", "users", "/"),
        sidebar_item("Analytics", "bar-chart-4", "/"),
        sidebar_item("Settings", "settings", "/"),
        spacing="1",
        width="100%",
    )


def sidebar() -> rx.Component:
    """Render the full sidebar with logo, nav, and user section.

    Desktop: fixed 16em sidebar.
    Mobile/Tablet: drawer overlay.
    """
    return rx.box(
        rx.desktop_only(
            rx.vstack(
                # Logo
                rx.hstack(
                    rx.el.div(class_name="amber-dot"),
                    rx.text(
                        "APEX CRM",
                        class_name="heading-display",
                        font_size="1.15rem",
                        color="var(--text-primary)",
                        letter_spacing="0.04em",
                    ),
                    align="center",
                    spacing="3",
                    padding_x="0.5rem",
                    padding_bottom="0.5rem",
                ),
                rx.separator(color_scheme="gray", size="4"),
                sidebar_items(),
                rx.spacer(),
                rx.separator(color_scheme="gray", size="4"),
                # User section
                rx.hstack(
                    rx.el.div("AU", class_name="user-avatar"),
                    rx.vstack(
                        rx.text(
                            "Admin User",
                            size="2",
                            weight="medium",
                            color="var(--text-primary)",
                            class_name="text-mono",
                        ),
                        rx.text(
                            "Sales Manager",
                            size="1",
                            color="var(--text-muted)",
                            class_name="text-mono",
                        ),
                        spacing="0",
                    ),
                    align="center",
                    spacing="3",
                    padding_x="0.5rem",
                    padding_y="0.5rem",
                    width="100%",
                ),
                spacing="4",
                align="start",
                **SIDEBAR_STYLE,
            ),
        ),
        rx.mobile_and_tablet(
            rx.drawer.root(
                rx.drawer.trigger(
                    rx.icon(
                        "align-justify",
                        size=28,
                        color="var(--text-primary)",
                        cursor="pointer",
                    ),
                ),
                rx.drawer.overlay(z_index="30"),
                rx.drawer.portal(
                    rx.drawer.content(
                        rx.vstack(
                            rx.hstack(
                                rx.hstack(
                                    rx.el.div(class_name="amber-dot"),
                                    rx.text(
                                        "APEX CRM",
                                        class_name="heading-display",
                                        font_size="1.15rem",
                                        color="var(--text-primary)",
                                    ),
                                    align="center",
                                    spacing="3",
                                ),
                                rx.spacer(),
                                rx.drawer.close(
                                    rx.icon(
                                        "x",
                                        size=24,
                                        cursor="pointer",
                                        color="var(--text-muted)",
                                    ),
                                ),
                                width="100%",
                                align="center",
                            ),
                            rx.separator(color_scheme="gray", size="4"),
                            sidebar_items(),
                            spacing="4",
                            width="100%",
                        ),
                        height="100%",
                        width="18em",
                        padding="1.5em",
                        background="var(--bg-surface)",
                        z_index="40",
                    ),
                ),
                direction="left",
            ),
            padding="1em",
        ),
    )
