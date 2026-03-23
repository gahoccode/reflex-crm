# Counter App Example

A complete counter application demonstrating Reflex basics.

## Full Code

```python
import reflex as rx

# State
class CounterState(rx.State):
    count: int = 0

    def increment(self):
        self.count += 1

    def decrement(self):
        self.count -= 1

    def reset(self):
        self.count = 0

    @rx.var
    def is_positive(self) -> bool:
        return self.count > 0

    @rx.var
    def is_negative(self) -> bool:
        return self.count < 0

# Page
@rx.page(route="/", title="Counter App")
def index():
    return rx.center(
        rx.card(
            rx.vstack(
                rx.heading("Counter App", size="7"),
                rx.text(
                    f"Count: {CounterState.count}",
                    size="8",
                    weight="bold",
                    color=rx.cond(
                        CounterState.is_positive,
                        "green",
                        rx.cond(CounterState.is_negative, "red", "gray"),
                    ),
                ),
                rx.hstack(
                    rx.button(
                        "-",
                        on_click=CounterState.decrement,
                        color_scheme="red",
                        size="3",
                    ),
                    rx.button(
                        "Reset",
                        on_click=CounterState.reset,
                        color_scheme="gray",
                        size="3",
                    ),
                    rx.button(
                        "+",
                        on_click=CounterState.increment,
                        color_scheme="green",
                        size="3",
                    ),
                    spacing="4",
                ),
                rx.cond(
                    CounterState.count == 0,
                    rx.text("Counter is at zero", color="gray"),
                    rx.cond(
                        CounterState.is_positive,
                        rx.text("Counter is positive", color="green"),
                        rx.text("Counter is negative", color="red"),
                    ),
                ),
                spacing="6",
                align="center",
            ),
            size="4",
        ),
        min_height="100vh",
    )

# App
app = rx.App()
app.add_page(index)
```

## Features Demonstrated

1. **Base state variable** - `count: int`
2. **Event handlers** - `increment`, `decrement`, `reset`
3. **Computed vars** - `is_positive`, `is_negative`
4. **Conditional rendering** - `rx.cond` for color and text
5. **Layout components** - `rx.center`, `rx.card`, `rx.vstack`, `rx.hstack`
6. **Button variants** - Different color schemes
7. **Responsive styling** - Text color based on state

## Running the App

```bash
# Save as counter_app.py
reflex init
reflex run
```

Open http://localhost:3000 to see the counter app.
