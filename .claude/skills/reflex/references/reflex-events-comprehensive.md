# Reflex Events Comprehensive Reference

Complete guide to event handling in Reflex.

## Table of Contents

1. [Setters](#setters)
2. [Yield Events](#yield-events)
3. [Chaining Events](#chaining-events)
4. [Special Events](#special-events)
5. [Page Load Events](#page-load-events)
6. [Background Events](#background-events)
7. [Event Actions](#event-actions)
8. [Decentralized Event Handlers](#decentralized-event-handlers)

---

## Setters

Setters are auto-generated methods for updating state variables. Reflex automatically creates a `set_variable_name` method for each state variable.

### Auto-Generated Setters

```python
import reflex as rx

class FormState(rx.State):
    username: str = ""
    email: str = ""
    password: str = ""

def form_example():
    return rx.vstack(
        # Two-way binding with auto-generated setter
        rx.input(
            value=FormState.username,
            on_change=FormState.set_username,
            placeholder="Username",
        ),

        # Email with setter
        rx.input(
            value=FormState.email,
            on_change=FormState.set_email,
            placeholder="Email",
            type="email",
        ),

        # Password with setter
        rx.input(
            value=FormState.password,
            on_change=FormState.set_password,
            placeholder="Password",
            type="password",
        ),
    )
```

### Setter Rules

| State Variable | Auto-Generated Setter |
|----------------|----------------------|
| `username: str` | `set_username(value: str)` |
| `email: str` | `set_email(value: str)` |
| `count: int` | `set_count(value: int)` |
| `items: List[str]` | `set_items(value: List[str])` |

### Manual State Updates

You can also modify state directly within event handlers:

```python
class CounterState(rx.State):
    count: int = 0

    def increment(self):
        # Direct state modification
        self.count += 1

    def reset(self):
        # Reset to zero
        self.count = 0
```

---

## Yield Events

The `yield` keyword in event handlers enables intermediate UI updates during long-running operations. This is essential for providing user feedback during async operations.

### Basic Yield Pattern

```python
import reflex as rx

class ImageState(rx.State):
    prompt: str = ""
    image_url: str = ""
    processing: bool = False
    complete: bool = False

    def get_image(self):
        # Start processing - UI updates immediately
        self.processing, self.complete = True, False
        yield  # <--- UI updates here

        # Perform long operation
        # ... API call or processing ...

        # Complete processing
        self.image_url = "https://example.com/image.png"
        self.processing, self.complete = False, True
        # Final UI update on completion

def image_generator():
    return rx.vstack(
        rx.input(
            placeholder="Enter a prompt..",
            on_blur=ImageState.set_prompt,
        ),
        rx.button(
            "Generate Image",
            on_click=ImageState.get_image,
            loading=ImageState.processing
        ),
        rx.cond(
            ImageState.complete,
            rx.image(src=ImageState.image_url),
        ),
    )
```

### Multiple Yields

```python
class ProgressState(rx.State):
    progress: int = 0
    status: str = ""

    def long_task(self):
        steps = ["Initializing...", "Processing...", "Finalizing..."]

        for i, step in enumerate(steps):
            self.status = step
            self.progress = (i + 1) / len(steps) * 100
            yield  # Update UI after each step

        self.status = "Complete!"
```

### Without Yield

If you omit `yield`, the UI only updates **after** the event handler completes:

```python
# Without yield - UI updates AFTER completion
def bad_example(self):
    self.processing = True
    # Long operation blocks UI update
    time.sleep(5)
    self.processing = False
    # UI updates only here

# With yield - UI updates DURING execution
def good_example(self):
    self.processing = True
    yield  # UI shows loading immediately
    time.sleep(5)
    self.processing = False
    # UI updates again
```

---

## Chaining Events

Event chaining allows you to call multiple event handlers in sequence or pass arguments between them.

### Lambda Wrappers for Arguments

```python
class CounterState(rx.State):
    count: int = 0

    def increment(self, amount: int):
        self.count += amount

def variable_counter():
    return rx.hstack(
        rx.heading(CounterState.count),
        # Pass arguments using lambda
        rx.button(
            "Increment by 1",
            on_click=lambda: CounterState.increment(1)
        ),
        rx.button(
            "Increment by 5",
            on_click=lambda: CounterState.increment(5)
        ),
        rx.button(
            "Increment by 10",
            on_click=lambda: CounterState.increment(10)
        ),
    )
```

### Chaining Multiple Handlers

```python
class FormState(rx.State):
    username: str = ""
    email: str = ""
    submitted: bool = False

    def validate_username(self):
        return len(self.username) >= 3

    def validate_email(self):
        return "@" in self.email

    def submit_form(self):
        # Chain validation logic
        if not self.validate_username():
            return rx.window_alert("Username too short")
        if not self.validate_email():
            return rx.window_alert("Invalid email")

        self.submitted = True
        return rx.window_alert("Form submitted!")

def form_with_validation():
    return rx.vstack(
        rx.input(
            value=FormState.username,
            on_change=FormState.set_username,
            placeholder="Username",
        ),
        rx.input(
            value=FormState.email,
            on_change=FormState.set_email,
            placeholder="Email",
        ),
        rx.button("Submit", on_click=FormState.submit_form),
    )
```

---

## Special Events

Special events are built-in browser events that Reflex provides for common interactions.

### Common Special Events

| Event | Description | Example Usage |
|-------|-------------|---------------|
| `on_click` | Button/element clicked | `rx.button("Click", on_click=State.handler)` |
| `on_change` | Input value changed | `rx.input(on_change=State.set_text)` |
| `on_blur` | Input lost focus | `rx.input(on_blur=State.validate)` |
| `on_focus` | Input gained focus | `rx.input(on_focus=State.show_hint)` |
| `on_mount` | Component mounted | `rx.box(on_mount=State.initialize)` |
| `on_unmount` | Component unmounted | `rx.box(on_unmount=State.cleanup)` |

### Event Handler Arguments

Some event triggers automatically pass arguments to handlers:

```python
class InputState(rx.State):
    text: str = ""

    # on_blur passes the input value as argument
    def update_text(self, new_text: str):
        self.text = new_text

def input_example():
    return rx.vstack(
        rx.heading(InputState.text),
        rx.input(
            placeholder="Type here...",
            on_blur=InputState.update_text,  # Passes value automatically
        ),
    )
```

### Matching Arguments

Event handlers must have the same number of arguments as the event trigger provides:

```python
class State(rx.State):
    # Correct - on_blur passes one argument (the value)
    def handle_blur(self, value: str):
        self.text = value

    # Error - wrong number of arguments
    def handle_blur_wrong(self):  # Missing argument
        pass
```

---

## Page Load Events

Page load events (`on_load`) allow you to execute code when a page is first loaded.

### Using on_load with @rx.page

```python
import reflex as rx

class PageState(rx.State):
    data: str = ""
    user_id: str = ""
    loading: bool = False

    def on_load(self):
        """Called when page loads."""
        self.loading = True
        # Fetch initial data
        self.data = "Welcome! Data loaded."
        self.loading = False

@rx.page(
    route="/dashboard",
    title="Dashboard",
    on_load=PageState.on_load,  # Execute on page load
)
def dashboard():
    return rx.vstack(
        rx.cond(
            PageState.loading,
            rx.spinner(),
            rx.vstack(
                rx.heading("Dashboard"),
                rx.text(PageState.data),
            ),
        ),
    )
```

### Accessing Route Parameters

```python
class UserProfileState(rx.State):
    user_id: str = ""
    username: str = ""

    def on_load(self):
        # Access route parameters
        self.user_id = rx.State.router.page.params.get("user_id", "")
        self.username = f"User {self.user_id}"

@rx.page(route="/users/[user_id]")
def user_profile():
    return rx.vstack(
        rx.heading("User Profile"),
        rx.text(f"User ID: {UserProfileState.user_id}"),
        rx.text(UserProfileState.username),
    )
```

### Multiple on_load Handlers

You can chain multiple operations in `on_load`:

```python
class AppState(rx.State):
    data: list = []
    config: dict = {}
    ready: bool = False

    def on_load(self):
        # Multiple initialization steps
        self.config = {"theme": "dark"}
        self.data = ["Item 1", "Item 2"]
        self.ready = True
```

---

## Background Events

Background events allow long-running operations to execute asynchronously without blocking the UI. Use the `@rx.event(background=True)` decorator.

### Basic Background Event

```python
import reflex as rx
import asyncio

class DataState(rx.State):
    data: list = []
    loading: bool = False
    error: str = ""

    @rx.event(background=True)
    async def fetch_data(self):
        """Run async task in background."""
        self.loading = True
        self.error = ""
        yield

        try:
            # Simulate API call
            await asyncio.sleep(3)
            self.data = ["Item 1", "Item 2", "Item 3"]
        except Exception as e:
            self.error = str(e)
        finally:
            self.loading = False

def data_loader():
    return rx.vstack(
        rx.button("Load Data", on_click=DataState.fetch_data),
        rx.cond(
            DataState.loading,
            rx.vstack(
                rx.spinner(),
                rx.text("Loading..."),
            ),
        ),
        rx.cond(
            DataState.error,
            rx.text(DataState.error, color="red"),
        ),
        rx.foreach(
            DataState.data,
            lambda item: rx.text(item),
        ),
    )
```

### Background Event with Progress

```python
class ProgressState(rx.State):
    progress: int = 0
    status: str = ""

    @rx.event(background=True)
    async def process_items(self):
        items = list(range(10))

        for i, item in enumerate(items):
            self.progress = int((i + 1) / len(items) * 100)
            self.status = f"Processing item {item}..."
            yield
            await asyncio.sleep(0.5)  # Simulate work

        self.status = "Complete!"
```

### Background Event Rules

| Rule | Description |
|------|-------------|
| Must be `async` | Background event handlers must be async functions |
| Use `@rx.event(background=True)` | Decorator enables background execution |
| Use `yield` for updates | Yield to send intermediate state updates |
| Non-blocking | UI remains responsive during execution |

---

## Event Actions

Event actions are built-in Reflex functions that perform common browser operations like alerts, redirects, and downloads.

### Navigation Actions

```python
import reflex as rx

class NavigationState(rx.State):
    def go_home(self):
        return rx.redirect("/")

    def go_external(self):
        return rx.redirect("https://reflex.dev", is_external=True)

    def go_back(self):
        return rx.back()

def navigation_example():
    return rx.vstack(
        rx.button("Home", on_click=NavigationState.go_home),
        rx.button("Reflex.dev", on_click=NavigationState.go_external),
        rx.button("Back", on_click=NavigationState.go_back),
    )
```

### Alert and Console Actions

```python
class AlertState(rx.State):
    message: str = ""

    def show_alert(self):
        return rx.window_alert("Hello from Reflex!")

    def log_to_console(self):
        return rx.console_log("Debug: Button clicked")

    def show_confirmation(self):
        return rx.window_alert("Operation complete!")

def alert_example():
    return rx.vstack(
        rx.button("Show Alert", on_click=AlertState.show_alert),
        rx.button("Console Log", on_click=AlertState.log_to_console),
        rx.button("Confirm", on_click=AlertState.show_confirmation),
    )
```

### Download Actions

```python
class DownloadState(rx.State):
    def download_file(self):
        # Download from URL
        return rx.download(url="/files/report.pdf")

    def download_data(self):
        # Download generated data
        return rx.download(
            data="Hello, World!",
            filename="hello.txt",
        )

def download_example():
    return rx.vstack(
        rx.button("Download PDF", on_click=DownloadState.download_file),
        rx.button("Download Text", on_click=DownloadState.download_data),
    )
```

### Clipboard Actions

```python
class ClipboardState(rx.State):
    copied_text: str = ""

    def copy_to_clipboard(self, text: str):
        self.copied_text = f"Copied: {text}"
        return rx.set_clipboard(text)

def clipboard_example():
    return rx.vstack(
        rx.button(
            "Copy Text",
            on_click=ClipboardState.copy_to_clipboard("Hello!"),
        ),
        rx.text(ClipboardState.copied_text),
    )
```

### Focus and Scroll Actions

```python
class FocusState(rx.State):
    def focus_input(self):
        return rx.set_focus("my-input")

    def scroll_to_element(self):
        return rx.scroll_to("target-section")

def focus_scroll_example():
    return rx.vstack(
        rx.input(id="my-input", placeholder="Focus me"),
        rx.button("Focus Input", on_click=FocusState.focus_input),

        rx.box(
            rx.text("Target content"),
            id="target-section",
            height="100px",
            margin_top="500px",
        ),
        rx.button("Scroll to Target", on_click=FocusState.scroll_to_element),
    )
```

### Complete Event Actions Reference

| Action | Description | Example |
|--------|-------------|---------|
| `rx.redirect(path)` | Navigate to route | `rx.redirect("/dashboard")` |
| `rx.redirect(url, is_external=True)` | Open external URL | `rx.redirect("https://example.com", is_external=True)` |
| `rx.back()` | Go back in history | `rx.back()` |
| `rx.window_alert(message)` | Show browser alert | `rx.window_alert("Hello!")` |
| `rx.console_log(message)` | Log to console | `rx.console_log("Debug")` |
| `rx.download(url)` | Download file | `rx.download("/file.pdf")` |
| `rx.download(data, filename)` | Download data | `rx.download("text", "file.txt")` |
| `rx.set_clipboard(text)` | Copy to clipboard | `rx.set_clipboard("text")` |
| `rx.set_focus(id)` | Focus element | `rx.set_focus("input-id")` |
| `rx.scroll_to(id)` | Scroll to element | `rx.scroll_to("section-id")` |

---

## Decentralized Event Handlers

Decentralized event handlers are defined at the component level using `rx.ComponentState`. Each component instance has its own isolated state and event handlers.

### Component-Level Event Handlers

```python
import reflex as rx

class ReusableCounter(rx.ComponentState):
    count: int = 0

    @rx.event
    def increment(self):
        self.count += 1

    @rx.event
    def decrement(self):
        self.count -= 1

    @classmethod
    def get_component(cls, **props):
        return rx.hstack(
            rx.button("-", on_click=cls.decrement),
            rx.text(cls.count),
            rx.button("+", on_click=cls.increment),
            **props,
        )

# Create component factory
reusable_counter = ReusableCounter.create

def multiple_counters():
    return rx.vstack(
        rx.heading("Independent Counters"),
        reusable_counter(),  # Each has isolated state
        reusable_counter(),
        reusable_counter(),
    )
```

### Event Handler Scoping

```python
class LocalState(rx.ComponentState):
    value: str = ""
    editing: bool = False

    @rx.event
    def start_edit(self):
        self.editing = True

    @rx.event
    def save_edit(self, new_value: str):
        self.value = new_value
        self.editing = False

    @classmethod
    def get_component(cls, **props):
        return rx.box(
            rx.cond(
                cls.editing,
                rx.input(
                    default_value=cls.value,
                    on_blur=cls.save_edit,
                ),
                rx.hstack(
                    rx.text(cls.value),
                    rx.button("Edit", on_click=cls.start_edit),
                ),
            ),
            **props,
        )

editable_text = LocalState.create
```

### Comparing Event Handler Types

| Feature | Global State (rx.State) | ComponentState |
|---------|------------------------|----------------|
| Scope | App-wide | Per component instance |
| Isolation | Shared across app | Isolated per instance |
| Use Case | Main app logic | Reusable components |
| Event Conflicts | Possible | No conflicts |

### Global vs Component Events

```python
# Global state - shared across app
class GlobalState(rx.State):
    global_count: int = 0

    def increment(self):
        self.global_count += 1  # Affects all references

# Component state - isolated per instance
class LocalCounter(rx.ComponentState):
    local_count: int = 0

    @rx.event
    def increment(self):
        self.local_count += 1  # Affects only this instance

local_counter = LocalCounter.create

def comparison():
    return rx.vstack(
        rx.heading(f"Global: {GlobalState.global_count}"),
        rx.button("Increment Global", on_click=GlobalState.increment),

        rx.heading("Local Counters (Independent)"),
        local_counter(),  # Independent counter 1
        local_counter(),  # Independent counter 2
        local_counter(),  # Independent counter 3
    )
```

---

## Resources

- [Reflex Documentation](https://reflex.dev/docs)
- [State Management](https://reflex.dev/docs/state)
- [Events Reference](https://reflex.dev/docs/api-reference/events)
