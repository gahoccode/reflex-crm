# Real-Time Collaboration Example

Complete example of a real-time collaborative counter using Reflex SharedState.

## Shared State Setup

```python
import reflex as rx

class CollaborativeCounter(rx.SharedState):
    """A counter shared across all connected clients."""

    count: int = 0
    last_action: str = "No actions yet"

    @rx.event
    async def increment(self):
        """Increment the counter for all connected clients."""
        self.count += 1
        self.last_action = f"Incremented to {self.count}"

    @rx.event
    async def decrement(self):
        """Decrement the counter for all connected clients."""
        self.count -= 1
        self.last_action = f"Decremented to {self.count}"

    @rx.event
    async def reset(self):
        """Reset the counter to zero."""
        self.count = 0
        self.last_action = "Reset to zero"

    @rx.event
    async def toggle_link(self):
        """Toggle connection to the shared state."""
        if self._linked_to:
            await self._unlink()
            self.last_action = "Disconnected from shared counter"
        else:
            await self._link_to("shared-global-counter")
            self.last_action = "Connected to shared counter"

    @rx.var
    def is_linked(self) -> bool:
        """Check if currently linked to shared state."""
        return bool(self._linked_to)

    @rx.var
    def connection_status(self) -> str:
        """Get human-readable connection status."""
        return "Connected" if self.is_linked else "Disconnected"
```

## Collaborative Counter UI

```python
def collaborative_counter():
    """A collaborative counter with connection controls."""

    return rx.center(
        rx.card(
            rx.vstack(
                # Header with connection status
                rx.hstack(
                    rx.heading("Collaborative Counter", size="6"),
                    rx.badge(
                        CollaborativeCounter.connection_status,
                        color_scheme="green" if CollaborativeCounter.is_linked else "gray",
                    ),
                    justify="between",
                    width="100%",
                ),

                rx.separator(),

                # Counter display
                rx.center(
                    rx.heading(
                        CollaborativeCounter.count,
                        size="9",
                        color=rx.color("accent", 9),
                    ),
                    padding="2em",
                ),

                # Last action display
                rx.text(
                    CollaborativeCounter.last_action,
                    color="gray",
                    text_align="center",
                ),

                rx.separator(),

                # Counter controls
                rx.hstack(
                    rx.button(
                        "Decrement",
                        on_click=CollaborativeCounter.decrement,
                        size="3",
                        color_scheme="red",
                        disabled=~CollaborativeCounter.is_linked,
                    ),
                    rx.button(
                        "Reset",
                        on_click=CollaborativeCounter.reset,
                        size="3",
                        variant="soft",
                        disabled=~CollaborativeCounter.is_linked,
                    ),
                    rx.button(
                        "Increment",
                        on_click=CollaborativeCounter.increment,
                        size="3",
                        color_scheme="green",
                        disabled=~CollaborativeCounter.is_linked,
                    ),
                    spacing="3",
                    width="100%",
                ),

                rx.separator(),

                # Connection toggle
                rx.button(
                    "Connect" if not CollaborativeCounter.is_linked else "Disconnect",
                    on_click=CollaborativeCounter.toggle_link,
                    size="3",
                    width="100%",
                    color_scheme="blue" if not CollaborativeCounter.is_linked else "gray",
                ),

                # Instructions
                rx.callout(
                    rx.vstack(
                        rx.text("How it works:", weight="medium"),
                        rx.text("1. Click Connect to join the shared counter"),
                        rx.text("2. All connected users see the same count"),
                        rx.text("3. Changes sync in real-time across all clients"),
                        rx.text("4. Click Disconnect to use a local counter"),
                        spacing="1",
                        align="start",
                    ),
                    icon="info",
                    variant="soft",
                ),

                spacing="4",
                width="100%",
            ),
            max_width="500px",
        ),
        min_height="100vh",
        background=rx.color("gray", 3),
    )
```

## Page Definition

```python
@rx.page(route="/collaborative-counter", title="Collaborative Counter")
def collaborative_counter_page():
    """The collaborative counter page."""
    return rx.vstack(
        collaborative_counter(),
    )
```

## Advanced Features

### Multiple Counters

```python
class TeamCounter(rx.SharedState):
    """Team-specific counter."""

    team_name: str = ""
    team_color: str = "blue"
    count: int = 0

    @rx.event
    async def increment(self):
        self.count += 1

    @rx.var
    def display_color(self) -> str:
        """Get the display color based on team."""
        colors = {
            "red": "red",
            "blue": "blue",
            "green": "green",
            "yellow": "yellow",
        }
        return colors.get(self.team_color, "gray")

def team_counter(team_name: str, team_color: str):
    """Create a team-specific counter component."""

    # Create a component factory with team-specific props
    def team_counter_component():
        return rx.card(
            rx.vstack(
                rx.heading(team_name, size="5"),
                rx.heading(TeamCounter.count, size="7"),
                rx.button(
                    f"Increment {team_name}",
                    on_click=TeamCounter.increment,
                    color_scheme=team_color,
                ),
                spacing="3",
            ),
            border=f"2px solid {rx.color(team_color, 9)}",
        )

    return team_counter_component
```

### Presence Awareness

```python
class PresenceState(rx.SharedState):
    """Track which users are online."""

    online_users: list = []
    current_user: str = ""

    @rx.event
    async def join(self, username: str):
        """User joins the session."""
        self.current_user = username
        if username not in self.online_users:
            self.online_users.append(username)

    @rx.event
    async def leave(self):
        """User leaves the session."""
        if self.current_user in self.online_users:
            self.online_users.remove(self.current_user)

    @rx.var
    def online_count(self) -> int:
        """Get the number of online users."""
        return len(self.online_users)

def presence_indicator():
    """Show online users."""

    return rx.hstack(
        rx.icon("users"),
        rx.text(f"{PresenceState.online_count} online"),
        rx.foreach(
            PresenceState.online_users,
            lambda user: rx.avatar(
                fallback=user[0].upper(),
                size="1",
                margin_left="-0.5em",
            ),
        ),
        align="center",
        spacing="2",
    )
```

### Real-Time Drawing Canvas

```python
class DrawingState(rx.SharedState):
    """Shared drawing canvas state."""

    strokes: list = []  # List of stroke coordinates
    current_stroke: list = []
    is_drawing: bool = False

    @rx.event
    async def start_stroke(self, coords: dict):
        """Start a new stroke."""
        self.is_drawing = True
        self.current_stroke = [coords]

    @rx.event
    async def continue_stroke(self, coords: dict):
        """Continue the current stroke."""
        if self.is_drawing:
            self.current_stroke.append(coords)

    @rx.event
    async def end_stroke(self):
        """End the current stroke."""
        if self.is_drawing:
            self.strokes.append(list(self.current_stroke))
            self.current_stroke = []
            self.is_drawing = False

    @rx.event
    async def clear_canvas(self):
        """Clear all strokes."""
        self.strokes = []
        self.current_stroke = []
```

## Deployment Notes

### Redis Requirement

For SharedState to work across multiple server instances, you need Redis:

```bash
# Install Redis locally (for development)
brew install redis  # macOS
sudo apt install redis-server  # Ubuntu

# Start Redis
redis-server

# Set Redis URL in environment
export REDIS_URL="redis://localhost:6379"
```

### Production Deployment

For production, use a managed Redis service:

```bash
# Set production Redis URL
export REDIS_URL="rediss://username:password@host:port"
```

## Key Features

1. **Real-time sync**: Changes propagate instantly to all clients
2. **Connection management**: Connect/disconnect from shared state
3. **Visual feedback**: Connection status badge
4. **Action history**: Shows last action taken
5. **Multiple counters**: Support for multiple independent shared states
6. **Presence awareness**: Track online users
7. **Persistent state**: State survives server restarts (with Redis)

## Use Cases

- **Multiplayer games**: Shared game state
- **Collaborative editing**: Shared document state
- **Live dashboards**: Shared metrics and KPIs
- **Real-time auctions**: Shared bidding state
- **Interactive presentations**: Shared slide navigation
- **Polls and surveys**: Shared voting results
