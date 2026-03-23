#!/usr/bin/env python3
"""
Template for creating reusable Reflex components with ComponentState.

This template shows how to create isolated, reusable components
that maintain their own state.
"""

import reflex as rx


class MyComponent(rx.ComponentState):
    """A reusable component with isolated state."""

    # Component state variables
    value: str = "default"
    count: int = 0
    active: bool = False

    # Event handlers
    @rx.event
    def set_value(self, value: str):
        """Update the value."""
        self.value = value

    @rx.event
    def increment(self):
        """Increment the counter."""
        self.count += 1

    @rx.event
    def toggle(self):
        """Toggle active state."""
        self.active = not self.active

    # Computed values
    @rx.var
    def display_text(self) -> str:
        """Get display text based on state."""
        return f"Value: {self.value}, Count: {self.count}, Active: {self.active}"

    @classmethod
    def get_component(cls, **props):
        """Return the component UI."""
        return rx.card(
            rx.vstack(
                rx.text(cls.display_text, size="3"),
                rx.input(
                    placeholder="Enter value",
                    on_blur=cls.set_value,
                ),
                rx.hstack(
                    rx.button("Increment", on_click=cls.increment, size="2"),
                    rx.button(
                        "Toggle" if not cls.active else "Active",
                        on_click=cls.toggle,
                        size="2",
                        color_scheme="green" if cls.active else "gray",
                    ),
                    spacing="2",
                ),
                spacing="3",
            ),
            **props,
        )


# Create component factory
# Usage: my_component() to create a new instance
my_component = MyComponent.create


# Example usage in a page
@rx.page(route="/")
def index():
    return rx.vstack(
        rx.heading("Reusable Components Demo"),
        my_component(),  # Instance 1 - independent state
        my_component(),  # Instance 2 - independent state
        my_component(),  # Instance 3 - independent state
        spacing="4",
    )
