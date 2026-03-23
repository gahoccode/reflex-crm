# Browser JavaScript in Reflex

Reflex compiles your Python frontend code into a JavaScript web application. While Reflex's Python API covers most use cases, you may need custom JavaScript to interop with Web APIs, use third-party libraries, or wrap low-level functionality.

## Why Custom JavaScript?

Consider custom JavaScript when you need to:
- Access browser APIs (Geolocation, Web Speech, Clipboard, etc.)
- Integrate third-party JavaScript libraries
- Wrap React components or hooks not available in Reflex
- Access client-side values (window.location, scroll position, etc.)
- Implement browser-specific features

## Four Ways to Execute JavaScript

| Method | Use Case | Example |
|--------|----------|---------|
| `rx.script` | Load inline/external scripts in `<head>` or body | Analytics, tracking pixels |
| `rx.call_script` | Evaluate JS from event handlers, get return value | Get scroll position, call loaded functions |
| `_get_hooks` / `_get_custom_code` | Wrap React components with hooks | Use useEffect, useState in custom components |
| `Var.create(_var_is_local=False)` | Create frontend-only variables | Store client-side computed values |

## Inline Scripts with `rx.script`

The `rx.script` component injects JavaScript code using Next.js `next/script` for efficient loading.

```python
import reflex as rx

def page():
    return rx.vstack(
        # Inline script in body
        rx.script("""
            console.log('Page loaded!');
            window.myFunction = function() {
                return 'Hello from browser!';
            };
        """),
        rx.button(
            "Call Function",
            on_click=State.call_browser_function,
        ),
    )
```

### Script in `<head>` (All Pages)

Load scripts in the head of all pages via `rx.App`:

```python
import reflex as rx

# Load analytics on all pages
app = rx.App(
    head_components=[
        rx.script(
            """
            window.dataLayer = window.dataLayer || [];
            function gtag(){dataLayer.push(arguments);}
            gtag('js', new Date());
            gtag('config', 'GA-XXXXX');
            """,
            src="https://www.googletagmanager.com/gtag/js?id=GA-XXXXX",
        ),
    ],
)
```

### Script Props

```python
rx.script(
    "console.log('Hello');",
    src="https://example.com/script.js",  # External script URL
    strategy="beforeInteractive",          # Loading strategy
    on_load=State.script_loaded,           # Event handler on load
)
```

**Strategy Options:**
- `"beforeInteractive"` - Load before page becomes interactive
- `"afterInteractive"` (default) - Load after page hydration
- `"lazyOnload"` - Load during browser idle time

## External Scripts

Load external scripts from assets or CDN:

```python
def page():
    return rx.vstack(
        # From assets directory
        rx.script(src="/my-script.js"),

        # From CDN
        rx.script(src="https://cdn.jsdelivr.net/npm/library@latest/dist/lib.js"),
    )
```

### Working with External Scripts

Use `rx.script` to load the library, then `rx.call_script` to call its functions:

```python
import reflex as rx

class ChartState(rx.State):
    chart_data: str = ""

    def load_chart_library(self):
        # Load Chart.js from CDN
        return rx.insert(
            rx.script(src="https://cdn.jsdelivr.net/npm/chart.js"),
        )

    def render_chart(self):
        # Call Chart.js function
        return rx.call_script(
            "new Chart(ctx, {type: 'bar', data: {...}});",
            callback=State.on_chart_rendered,
        )

def page():
    return rx.vstack(
        rx.button("Load Library", on_click=ChartState.load_chart_library),
        rx.button("Render Chart", on_click=ChartState.render_chart),
        rx.canvas(id="chart-canvas"),
    )
```

## Calling JavaScript with `rx.call_script`

`rx.call_script` evaluates JavaScript code from an event handler and optionally returns the result.

### Basic Usage

```python
class BrowserState(rx.State):
    def show_alert(self):
        return rx.call_script("alert('Hello from Reflex!')")

    def log_message(self):
        return rx.call_script("console.log('This runs in the browser')")
```

### Getting Return Values

Use the `callback` parameter to receive the JavaScript result in Python:

```python
class BrowserState(rx.State):
    message: str = ""

    def get_window_location(self):
        return rx.call_script(
            "return window.location.href;",
            callback=State.set_location,
        )

    def set_location(self, location: str):
        self.message = f"You are at: {location}"
```

### Accessing Client-Side Values

```python
class ClientState(rx.State):
    scroll_y: int = 0
    viewport_height: int = 0
    viewport_width: int = 0

    def get_scroll_position(self):
        return rx.call_script(
            "return window.scrollY;",
            callback=State.set_scroll_position,
        )

    def set_scroll_position(self, position: float):
        self.scroll_y = int(position)

    def get_viewport_size(self):
        return rx.call_script(
            "return {height: window.innerHeight, width: window.innerWidth};",
            callback=State.set_viewport_size,
        )

    def set_viewport_size(self, size: dict):
        self.viewport_height = size["height"]
        self.viewport_width = size["width"]

def page():
    return rx.vstack(
        rx.text(f"Scroll: {ClientState.scroll_y}px"),
        rx.text(f"Viewport: {ClientState.viewport_width}x{ClientState.viewport_height}"),
        rx.button("Get Info", on_click=ClientState.get_scroll_position),
    )
```

### Passing Arguments to JavaScript

```python
class ScriptState(rx.State):
    def greet_user(self, name: str):
        return rx.call_script(
            f"console.log('Hello, ' + {name} + '!');",
        )
```

### Calling Loaded Functions

```python
# Load a library that defines window.myLib.doSomething()
rx.script(src="/my-library.js")

class State(rx.State):
    def use_library(self):
        return rx.call_script(
            "return window.myLib.doSomething();",
            callback=State.handle_result,
        )

    def handle_result(self, result):
        print(f"Library returned: {result}")
```

## React Hooks in Custom Components

To use React hooks directly, subclass `rx.Component` and return hook code via `add_hooks()`.

### Basic Hook Component

Use `rx.Fragment` when the hook has no visual element:

```python
import reflex as rx

class WindowSizeHook(rx.Fragment):
    """Hook to track window size changes."""

    def _get_hooks(self) -> list[str]:
        return [
            """
            const [windowSize, setWindowSize] = React.useState({width: 0, height: 0});
            React.useEffect(() => {
                const handleResize = () => setWindowSize({
                    width: window.innerWidth,
                    height: window.innerHeight
                });
                window.addEventListener('resize', handleResize);
                return () => window.removeEventListener('resize', handleResize);
            }, []);
            """
        ]

# Create component factory
window_size_hook = WindowSizeHook.create
```

### Component with Visual Output and Hooks

```python
import reflex as rx

class LocalStorageComponent(rx.Component):
    """Component that syncs with localStorage."""

    # Define component tag and attributes
    tag = "Div"
    library: str = "Custom"

    def _get_custom_code(self) -> str:
        """Code outside render function (e.g., helper functions)."""
        return """
        function getLocalStorage(key) {
            return localStorage.getItem(key) || '';
        }
        function setLocalStorage(key, value) {
            localStorage.setItem(key, value);
        }
        """

    def _get_hooks(self) -> list[str]:
        """React hooks for this component."""
        return [
            """
            const [value, setValue] = React.useState('');
            React.useEffect(() => {
                setValue(getLocalStorage(props.key));
            }, [props.key]);
            React.useEffect(() => {
                setLocalStorage(props.key, value);
            }, [value, props.key]);
            """
        ]

    @classmethod
    def create(cls, **props):
        """Create the component with default props."""
        return super().create(**props)

# Use the component
def page():
    return rx.vstack(
        LocalStorageComponent.create(key="my-data"),
        rx.input(
            placeholder="Type something...",
            on_blur=State.save_to_storage,
        ),
    )
```

### Global Hotkeys Example

This pattern registers keyboard shortcuts on the document:

```python
import reflex as rx

class GlobalHotkey(rx.Fragment):
    """Register global keyboard shortcuts."""

    def _get_custom_code(self) -> str:
        return """
        function registerHotkey(key, callback) {
            const handler = (e) => {
                if (e.key === key && !e.repeat) {
                    callback(e);
                }
            };
            document.addEventListener('keydown', handler);
            return () => document.removeEventListener('keydown', handler);
        }
        """

    def _get_hooks(self) -> list[str]:
        return [
            """
            React.useEffect(() => {
                const cleanup = registerHotkey(props.key, () => {
                    window.chainedEvent(props.on_trigger);
                });
                return cleanup;
            }, [props.key, props.on_trigger]);
            """
        ]

# Create component factory
global_hotkey = GlobalHotkey.create

class State(rx.State):
    def handle_save_hotkey(self):
        print("Ctrl+S pressed - Saving...")

def page():
    return rx.vstack(
        rx.text("Press Ctrl+S to save"),
        # Register Ctrl+S hotkey
        global_hotkey(key="s", on_trigger=State.handle_save_hotkey),
    )
```

## Frontend-Only Variables

Use `Var.create` with `_var_is_local=False` to create variables that only exist on the frontend:

```python
import reflex as rx

class LocalVarState(rx.State):
    # Create a frontend-only variable
    window_width = Var.create(
        _var_name="window.innerWidth",
        _var_is_local=False,
    )

    @rx.var
    def is_mobile(self) -> bool:
        # Use frontend var in computed var
        return self.window_width < 768

def page():
    return rx.cond(
        LocalVarState.is_mobile,
        rx.text("Mobile view"),
        rx.text("Desktop view"),
    )
```

## Common Patterns

### Pattern 1: Browser API Access

```python
class BrowserAPIState(rx.State):
    def get_current_position(self):
        return rx.call_script(
            """
            return navigator.geolocation.getCurrentPosition(
                (pos) => pos.coords,
                (err) => null
            );
            """,
            callback=State.on_position_received,
        )

    def copy_to_clipboard(self, text: str):
        return rx.call_script(
            f"navigator.clipboard.writeText('{text}');",
        )
```

### Pattern 2: Third-Party Library Integration

```python
def page():
    return rx.vstack(
        # Load Stripe.js
        rx.script(src="https://js.stripe.com/v3/"),

        rx.button(
            "Checkout",
            on_click=State.open_stripe_checkout,
        ),
    )

class State(rx.State):
    def open_stripe_checkout(self):
        return rx.call_script(
            "stripe.redirectToCheckout({sessionId: '...'});",
        )
```

### Pattern 3: Scroll to Element

```python
class ScrollState(rx.State):
    def scroll_to_element(self, element_id: str):
        return rx.call_script(
            f"""
            document.getElementById('{element_id}')
                .scrollIntoView({{behavior: 'smooth'}});
            """,
        )
```

### Pattern 4: Focus Management

```python
class FocusState(rx.State):
    def focus_input(self, input_id: str):
        return rx.call_script(
            f"document.getElementById('{input_id}').focus();",
        )
```

### Pattern 5: Detect User Inactivity

```python
class InactivityHook(rx.Fragment):
    """Detect user inactivity and trigger event."""

    def _get_hooks(self) -> list[str]:
        return [
            """
            React.useEffect(() => {
                let timeout;
                const resetTimer = () => {
                    clearTimeout(timeout);
                    timeout = setTimeout(() => {
                        window.chainedEvent(props.on_inactive);
                    }, props.timeout_ms || 300000); // 5 min default
                };
                window.addEventListener('mousemove', resetTimer);
                window.addEventListener('keypress', resetTimer);
                resetTimer();
                return () => {
                    clearTimeout(timeout);
                    window.removeEventListener('mousemove', resetTimer);
                    window.removeEventListener('keypress', resetTimer);
                };
            }, [props.timeout_ms, props.on_inactive]);
            """
        ]

inactivity_tracker = InactivityHook.create
```

## Best Practices

1. **Minimize custom JavaScript** - Use Reflex's Python API when possible
2. **Prefer `rx.script` + `rx.call_script`** - Cleaner than custom components
3. **Handle errors gracefully** - JavaScript errors can break your app
4. **Test cross-browser** - JavaScript behavior varies across browsers
5. **Document external dependencies** - Note which libraries your code requires
6. **Use callbacks for async operations** - Promise-based code should use callbacks
7. **Clean up side effects** - Remove event listeners in `useEffect` cleanup

## Troubleshooting

### Script Not Loading

```python
# Check script loading order
rx.script(
    src="https://cdn.example.com/library.js",
    strategy="afterInteractive",  # Try different strategy
)
```

### `rx.call_script` Not Working

```python
# Ensure script is loaded before calling functions
class State(rx.State):
    script_loaded: bool = False

    def on_script_load(self):
        self.script_loaded = True

    def call_function(self):
        if not self.script_loaded:
            return rx.window_alert("Library not loaded yet")
        return rx.call_script("window.lib.function()")
```

### Hook Not Triggering

```python
# Ensure chainedEvent is used correctly
def _get_hooks(self) -> list[str]:
    return [
        """
        React.useEffect(() => {
            // Correct: Use window.chainedEvent
            window.chainedEvent(props.on_event);
            // Wrong: props.on_event() - won't work
        }, [props.on_event]);
        """
    ]
```

## Available Pip Packages

Some JavaScript integrations are available as pip packages:

- `reflex-global-hotkey` - Global keyboard shortcuts (example above)
- `reflex-recaptcha` - Google reCAPTCHA integration
- `reflex-google-analytics` - Google Analytics tracking

Check [PyPI](https://pypi.org/search/?q=reflex) for more community packages.

## See Also

- [Plugins](reflex-plugins.md) - Extending Reflex with compilation plugins
- [Events](reflex-events-comprehensive.md) - Event handling and handlers
- [Custom Components](../refs/components-guide.md) - Building reusable components
- [Reflex Configuration](../SKILL.md#configuration-file-rxconfigpy) - App configuration
