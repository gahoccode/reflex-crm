---
name: reflex
description: Build full-stack web apps in pure Python with reactive state management, built-in components, charts, and tables. No JavaScript required. Ideal for Python developers building dashboards, internal tools, and data-driven applications.
version: 0.1.0
---

# Reflex Framework

Build full-stack web applications in pure Python without writing JavaScript. Reflex provides reactive state management, 60+ built-in UI components, charts, tables, and real-time updates.

## When to Use This Skill

- Building web apps without JavaScript experience
- Creating dashboards and admin panels
- Developing data-driven applications with charts
- Building internal tools and prototypes
- Migrating from Streamlit to more powerful framework
- Creating real-time collaborative applications
- Deploying Python web apps with minimal configuration

## Core Concepts

### 1. Pure Python Web Development

Reflex compiles your Python code to a React frontend, handling:
- State synchronization between frontend and backend
- Event handling and routing
- Hot reloading during development
- Production deployment with single command

### 2. Reactive State Management

State variables automatically trigger UI updates:
- **Base vars**: Primitive and collection types with type annotations
- **Computed vars**: Derived values using `@rx.var` decorator
- **Auto-generated setters**: `set_variable_name` for each state var
- **Background events**: Async operations without blocking UI

### 3. Three State Types

| Type | Scope | Use Case |
|------|-------|----------|
| `rx.State` | Global (app-wide) | Main application state |
| `rx.ComponentState` | Per component instance | Reusable components with isolated state |
| `rx.SharedState` | Across clients (via token) | Real-time collaboration features |

## Installation

### Requirements

**Python 3.10 or higher** is required.

### Quick Start with uv (Recommended)

```bash
# Install uv if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create project directory
mkdir my-reflex-app
cd my-reflex-app

# Initialize project
uv init

# Add Reflex
uv add reflex

# Initialize Reflex app
uv run reflex init

# Run development server (http://localhost:3000)
uv run reflex run
```

### Alternative Installation Methods

```bash
# Using venv
python3 -m venv .venv
source .venv/bin/activate
pip install reflex
reflex init

# Using conda
conda create -n reflex-env python=3.10
conda activate reflex-env
pip install reflex
reflex init

# Using poetry
poetry init
poetry add reflex
reflex init
```

### Apple Silicon Setup

For Mac M1/M2/M3, install Rosetta 2:

```bash
softwareupdate --install-rosetta
```

### Configuration File (rxconfig.py)

```python
import reflex as rx

config = rx.Config(
    app_name="my_app",
    frontend_port=3000,
    backend_port=8000,
)
```

### Environment Variables

```bash
# Override ports
export FRONTEND_PORT=3001
export BACKEND_PORT=8001

# Override app name
export APP_NAME="my_app"

# Custom Reflex directory
export REFLEX_DIR="/path/to/custom/reflex"
```

### CLI Arguments

```bash
# Override port settings
reflex run --frontend-port 3001 --backend-port 8001

# Run in production mode
reflex run --frontend-only

# Enable debug logging
reflex run --loglevel debug
```

## State Management

### Pattern 1: Base State (rx.State)

Global application state with reactive variables:

```python
import reflex as rx
from typing import List

class TodoState(rx.State):
    # Base vars with type annotations
    items: List[str] = []
    new_item: str = ""

    # Event handler
    def add_item(self):
        if self.new_item.strip():
            self.items.append(self.new_item)
            self.new_item = ""

    # Computed var - auto-updates
    @rx.var
    def item_count(self) -> int:
        return len(self.items)

    # Background event - non-blocking
    @rx.event(background=True)
    async def fetch_data(self):
        import asyncio
        await asyncio.sleep(1)
        self.items = ["Fetched item 1", "Fetched item 2"]

def todo_app():
    return rx.vstack(
        rx.heading(f"Todo List ({TodoState.item_count} items)"),
        rx.hstack(
            rx.input(
                value=TodoState.new_item,
                on_change=TodoState.set_new_item,  # Auto-generated setter
                placeholder="Enter a todo item",
            ),
            rx.button("Add", on_click=TodoState.add_item),
        ),
        rx.foreach(
            TodoState.items,
            lambda item: rx.hstack(
                rx.text(item),
                rx.button("Delete", on_click=lambda: TodoState.delete_item(item)),
            ),
        ),
    )
```

### Pattern 2: Component State (rx.ComponentState)

Isolated state per component instance:

```python
class ReusableCounter(rx.ComponentState):
    count: int = 0

    @rx.event
    def increment(self):
        self.count += 1

    @classmethod
    def get_component(cls, **props):
        return rx.hstack(
            rx.button("+", on_click=cls.increment),
            rx.text(cls.count),
            **props,
        )

# Create component factory
reusable_counter = ReusableCounter.create

def multiple_counters():
    return rx.vstack(
        reusable_counter(),  # Independent counter 1
        reusable_counter(),  # Independent counter 2
        reusable_counter(),  # Independent counter 3
    )
```

### Pattern 3: Shared State (rx.SharedState)

State synchronized across multiple clients:

```python
class CollaborativeCounter(rx.SharedState):
    count: int = 0

    @rx.event
    async def toggle_link(self):
        if self._linked_to:
            return await self._unlink()
        else:
            linked_state = await self._link_to("shared-global-counter")
            linked_state.count += 1

    @rx.var
    def is_linked(self) -> bool:
        return bool(self._linked_to)

def shared_counter():
    return rx.vstack(
        rx.text(f"Count: {CollaborativeCounter.count}"),
        rx.button(
            "Link" if not CollaborativeCounter.is_linked else "Unlink",
            on_click=CollaborativeCounter.toggle_link,
        ),
    )
```

## Vars (Variables)

### Base Vars

```python
class AppState(rx.State):
    # Primitive types
    count: int = 0
    name: str = ""
    active: bool = False
    price: float = 0.0

    # Collections
    items: List[str] = []
    tags: Dict[str, str] = {}
    numbers: List[int] = [1, 2, 3]

# Referencing vars in components
def example():
    return rx.text(f"Count: {AppState.count}")
```

### Auto-Generated Setters

For each base var, Reflex generates `set_variable_name`:

```python
class FormState(rx.State):
    username: str = ""
    email: str = ""

# Auto-generated: FormState.set_username(value: str)
# Auto-generated: FormState.set_email(value: str)

def form():
    return rx.vstack(
        rx.input(
            value=FormState.username,
            on_change=FormState.set_username,  # Auto-generated
        ),
        rx.input(
            value=FormState.email,
            on_change=FormState.set_email,  # Auto-generated
        ),
    )
```

### Computed Vars

```python
class ShoppingCart(rx.State):
    items: List[Dict[str, float]] = []
    tax_rate: float = 0.08

    @rx.var
    def subtotal(self) -> float:
        return sum(item.get("price", 0) for item in self.items)

    @rx.var
    def tax(self) -> float:
        return self.subtotal * self.tax_rate

    @rx.var
    def total(self) -> float:
        return self.subtotal + self.tax

def cart_display():
    return rx.vstack(
        rx.text(f"Subtotal: ${ShoppingCart.subtotal:.2f}"),
        rx.text(f"Tax: ${ShoppingCart.tax:.2f}"),
        rx.text(f"Total: ${ShoppingCart.total:.2f}"),
    )
```

### Cached Computed Vars

For expensive computations:

```python
class DataState(rx.State):
    raw_data: List[Dict] = []

    @rx.cached_var
    def processed_data(self) -> List[Dict]:
        # Expensive operation - cached until dependencies change
        return [process(item) for item in self.raw_data]
```

### Var Operations

```python
class MathState(rx.State):
    count: int = 0
    price: float = 19.99

def operations():
    return rx.vstack(
        # Math operations
        rx.text(f"Count + 1: {MathState.count + 1}"),
        rx.text(f"Price * 2: {MathState.price * 2}"),

        # Comparisons
        rx.cond(
            MathState.count > 10,
            rx.text("Count is high!"),
        ),

        # Even/odd check
        rx.cond(
            MathState.count % 2 == 0,
            rx.text("Even"),
            rx.text("Odd"),
        ),
    )
```

### Custom Vars (Dataclass)

```python
import dataclasses

@dataclasses.dataclass
class Translation:
    original_text: str
    translated_text: str
    source_language: str = "auto"
    target_language: str = "en"

class TranslationState(rx.State):
    input_text: str = "Hola Mundo"
    current_translation: Translation = Translation(
        original_text="",
        translated_text=""
    )

def translation_example():
    return rx.vstack(
        rx.input(
            on_blur=TranslationState.set_input_text,
            default_value=TranslationState.input_text,
        ),
        rx.text(TranslationState.current_translation.translated_text),
    )
```

### Custom Vars (TypedDict)

```python
from typing import TypedDict

class User(TypedDict):
    id: int
    name: str
    email: str
    active: bool

class UserState(rx.State):
    current_user: User = {
        "id": 1,
        "name": "John Doe",
        "email": "john@example.com",
        "active": True,
    }

def user_display():
    return rx.vstack(
        rx.text(UserState.current_user["name"]),
        rx.cond(
            UserState.current_user["active"],
            rx.text("Active User"),
        ),
    )
```

### Custom Vars (Pydantic)

```python
from pydantic import BaseModel

class Product(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool = True

class ProductState(rx.State):
    product: Product = Product(
        id=1,
        name="Widget",
        price=19.99,
    )

def product_display():
    return rx.vstack(
        rx.heading(ProductState.product.name),
        rx.text(f"Price: ${ProductState.product.price}"),
        rx.cond(
            ProductState.product.in_stock,
            rx.text("In Stock", color="green"),
        ),
    )
```

## Events

### Setters (Auto-Generated)

```python
class FormState(rx.State):
    username: str = ""
    email: str = ""

def form_example():
    return rx.vstack(
        rx.input(
            value=FormState.username,
            on_change=FormState.set_username,
        ),
        rx.input(
            value=FormState.email,
            on_change=FormState.set_email,
        ),
    )
```

### Yield Events

Provide intermediate UI updates during long operations:

```python
class ImageState(rx.State):
    prompt: str = ""
    image_url: str = ""
    processing: bool = False

    def get_image(self):
        self.processing = True
        yield  # UI updates immediately

        # Long operation (API call, processing)
        self.image_url = "https://example.com/image.png"
        self.processing = False
        # Final UI update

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
            ImageState.processing == False,
            rx.image(src=ImageState.image_url),
        ),
    )
```

### Chaining Events

```python
class CounterState(rx.State):
    count: int = 0

    def increment(self, amount: int):
        self.count += amount

def variable_counter():
    return rx.hstack(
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

### Special Events

| Event | Description | Example |
|-------|-------------|---------|
| `on_click` | Element clicked | `on_click=State.handler` |
| `on_change` | Input value changed | `on_change=State.set_text` |
| `on_blur` | Input lost focus | `on_blur=State.validate` |
| `on_focus` | Input gained focus | `on_focus=State.show_hint` |
| `on_mount` | Component mounted | `on_mount=State.initialize` |
| `on_unmount` | Component unmounted | `on_unmount=State.cleanup` |

### Page Load Events

```python
class PageState(rx.State):
    data: str = ""
    user_id: str = ""

    def on_load(self):
        """Called when page loads."""
        self.data = "Welcome! Data loaded."

@rx.page(
    route="/dashboard",
    title="Dashboard",
    on_load=PageState.on_load,
)
def dashboard():
    return rx.vstack(
        rx.heading("Dashboard"),
        rx.text(PageState.data),
    )
```

### Background Events

```python
class DataState(rx.State):
    data: list = []
    loading: bool = False

    @rx.event(background=True)
    async def fetch_data(self):
        """Run async task in background."""
        self.loading = True
        yield

        # Simulate API call
        await asyncio.sleep(3)
        self.data = ["Item 1", "Item 2", "Item 3"]
        self.loading = False

def data_loader():
    return rx.vstack(
        rx.button("Load Data", on_click=DataState.fetch_data),
        rx.cond(
            DataState.loading,
            rx.spinner(),
        ),
        rx.foreach(
            DataState.data,
            lambda item: rx.text(item),
        ),
    )
```

### Event Actions

```python
class NavigationState(rx.State):
    def go_home(self):
        return rx.redirect("/")

    def go_external(self):
        return rx.redirect("https://reflex.dev", is_external=True)

    def go_back(self):
        return rx.back()

    def show_alert(self):
        return rx.window_alert("Hello!")

    def download_file(self):
        return rx.download(url="/files/report.pdf")

    def copy_text(self, text: str):
        return rx.set_clipboard(text)

    def focus_input(self):
        return rx.set_focus("my-input")

    def scroll_to_target(self):
        return rx.scroll_to("target-section")
```

## Charts & Visualization

### Recharts (Built-in)

```python
data = [
    {"name": "Page A", "uv": 4000, "pv": 2400},
    {"name": "Page B", "uv": 3000, "pv": 1398},
    {"name": "Page C", "uv": 2000, "pv": 9800},
]

def area_chart():
    return rx.recharts.area_chart(
        rx.recharts.area(
            data_key="uv",
            stroke=rx.color("accent", 9),
            fill=rx.color("accent", 8),
        ),
        rx.recharts.x_axis(data_key="name"),
        rx.recharts.y_axis(),
        data=data,
        width="100%",
        height=300,
    )

def bar_chart():
    return rx.recharts.bar_chart(
        rx.recharts.bar(
            data_key="value",
            stroke=rx.color("accent", 9),
            fill=rx.color("accent", 8),
        ),
        rx.recharts.x_axis(data_key="name"),
        rx.recharts.y_axis(),
        data=State.users_for_graph,
        width="100%",
        height=250,
    )

def line_chart():
    return rx.recharts.line_chart(
        rx.recharts.line(
            data_key="pv",
            type_="monotone",
            stroke="#ff7300"
        ),
        rx.recharts.x_axis(data_key="name"),
        rx.recharts.y_axis(),
        data=data,
        width="100%",
        height=250,
    )

def pie_chart():
    data = [
        {"name": "Group A", "value": 400},
        {"name": "Group B", "value": 300},
        {"name": "Group C", "value": 300},
    ]
    return rx.recharts.pie_chart(
        rx.recharts.pie(
            data=data,
            data_key="value",
            name_key="name",
            fill="#8884d8",
            label=True,
        ),
        width="100%",
        height=300,
    )

def radar_chart():
    data = [
        {"subject": "Math", "A": 120, "B": 110, "fullMark": 150},
        {"subject": "English", "A": 86, "B": 130, "fullMark": 150},
    ]
    return rx.recharts.radar_chart(
        rx.recharts.radar(
            data_key="A",
            stroke="#8884d8",
            fill="#8884d8",
        ),
        rx.recharts.polar_grid(),
        rx.recharts.polar_angle_axis(data_key="subject"),
        rx.recharts.polar_radius_axis(angle=90, domain=[0, 150]),
        data=data,
        width="100%",
        height=300,
    )

def composed_chart():
    return rx.recharts.composed_chart(
        rx.recharts.area(data_key="uv", stroke="#8884d8", fill="#8884d8"),
        rx.recharts.bar(data_key="amt", bar_size=20, fill="#413ea0"),
        rx.recharts.line(data_key="pv", type_="monotone", stroke="#ff7300"),
        rx.recharts.x_axis(data_key="name"),
        rx.recharts.y_axis(),
        data=data,
        height=250,
        width="100%",
    )
```

### Plotly Charts

```python
import plotly.graph_objects as go

class ChartState(rx.State):
    @rx.var
    def bar_chart(self) -> go.Figure:
        fig = go.Figure(data=[
            go.Bar(x=["A", "B", "C", "D"], y=[10, 20, 15, 25])
        ])
        fig.update_layout(title="Sales by Category")
        return fig

def plotly_example():
    return rx.plotly(
        data=ChartState.bar_chart,
        use_resize_handler=True,
    )
```

### Matplotlib/Pyplot

Install: `pip install reflex-pyplot`

```python
import matplotlib.pyplot as plt

class PyplotState(rx.State):
    @rx.var
    def matplotlib_figure(self):
        fig, ax = plt.subplots()
        ax.plot([1, 2, 3, 4], [1, 4, 2, 3])
        ax.set_title("Matplotlib Chart")
        return fig

def pyplot_example():
    return rx.pyplot(data=PyplotState.matplotlib_figure)
```

## Tables & Grids

### Data Table

```python
class TableState(rx.State):
    data: List[List] = [
        ["John", 28, "Engineer"],
        ["Jane", 34, "Designer"],
        ["Bob", 45, "Manager"],
    ]
    columns: List[str] = ["Name", "Age", "Role"]

def data_table_example():
    return rx.vstack(
        # Basic table
        rx.data_table(
            data=TableState.data,
            columns=TableState.columns,
        ),

        # With features
        rx.data_table(
            data=TableState.data,
            columns=TableState.columns,
            search=True,
            sort=True,
            resizable=True,
            pagination=True,
        ),

        # With pagination config
        rx.data_table(
            data=TableState.data,
            columns=TableState.columns,
            pagination={"limit": 5},
        ),
    )
```

### Dynamic Lists (foreach)

```python
class ListState(rx.State):
    items: list[str] = ["Apple", "Banana", "Cherry"]

def list_example():
    return rx.box(
        rx.foreach(ListState.items, lambda item: rx.list.item(item)),
    )
```

### Grid Layout

```python
def grid_example():
    return rx.grid(
        rx.box("1", background="red", height="50px"),
        rx.box("2", background="green", height="50px"),
        rx.box("3", background="blue", height="50px"),
        rx.box("4", background="yellow", height="50px"),
        columns="2",
        spacing="2",
        width="100%",
    )
```

## Built-in UI Components

### Display Components

```python
def display_components():
    return rx.vstack(
        # Avatar
        rx.avatar(
            src="https://example.com/avatar.png",
            fallback="JD",
            size="lg",
        ),

        # Badge
        rx.badge(
            "New",
            color_scheme="green",
            variant="solid",
        ),

        # Callout
        rx.callout(
            "Important information",
            icon="info",
            variant="soft",
        ),

        # Code block
        rx.code(
            "print('Hello, World!')",
            language="python",
        ),

        # Icon
        rx.icon("tag", tag="lucide-check"),

        # Progress
        rx.progress(value=50),

        # Spinner
        rx.spinner(size="lg", color="blue"),
    )
```

### Interactive Components

```python
def interactive_components():
    return rx.vstack(
        # Button variants
        rx.button("Solid", variant="solid"),
        rx.button("Soft", variant="soft"),
        rx.button("Outline", variant="outline"),
        rx.button("Ghost", variant="ghost"),

        # Button sizes
        rx.button("Small", size="1"),
        rx.button("Medium", size="2"),
        rx.button("Large", size="3"),

        # Color schemes
        rx.button("Blue", color_scheme="blue"),
        rx.button("Red", color_scheme="red"),
        rx.button("Green", color_scheme="green"),

        # Accordion
        rx.accordion.root(
            rx.accordion.item(
                rx.accordion.trigger("Section 1"),
                rx.accordion.content("Content for section 1"),
                value="item-1",
            ),
            rx.accordion.item(
                rx.accordion.trigger("Section 2"),
                rx.accordion.content("Content for section 2"),
                value="item-2",
            ),
        ),

        # Tabs
        rx.tabs.root(
            rx.tabs.list(
                rx.tabs.trigger("Tab 1", value="tab-1"),
                rx.tabs.trigger("Tab 2", value="tab-2"),
            ),
            rx.tabs.content("Content 1", value="tab-1"),
            rx.tabs.content("Content 2", value="tab-2"),
        ),
    )
```

## Forms & Input

### Text Input Form

```python
class FormState(rx.State):
    username: str = ""
    email: str = ""
    password: str = ""

    @rx.var
    def is_valid(self) -> bool:
        return len(self.username) >= 3 and "@" in self.email and len(self.password) >= 8

    def submit_form(self):
        if self.is_valid:
            print(f"Submitting: {self.username}, {self.email}")

def form_example():
    return rx.vstack(
        rx.heading("Sign Up Form"),

        rx.input(
            value=FormState.username,
            on_change=FormState.set_username,
            placeholder="Username",
        ),

        rx.input(
            value=FormState.email,
            on_change=FormState.set_email,
            placeholder="Email",
            type="email",
        ),

        rx.input(
            value=FormState.password,
            on_change=FormState.set_password,
            placeholder="Password (min 8 characters)",
            type="password",
        ),

        rx.button(
            "Submit",
            disabled=~FormState.is_valid,
            on_click=FormState.submit_form,
        ),
    )
```

### File Upload

```python
class UploadState(rx.State):
    files: List[str] = []
    uploading: bool = False

    async def handle_upload(self, files: List[rx.UploadFile]):
        self.uploading = True
        for file in files:
            upload_data = await file.read()
            outfile = rx.get_upload_dir() / file.filename
            with outfile.open("wb") as f:
                f.write(upload_data)
            self.files.append(file.filename)
        self.uploading = False

def upload_example():
    return rx.vstack(
        rx.upload(
            rx.vstack(
                rx.button("Select Files"),
                rx.text("Or drag and drop files here"),
            ),
            id="upload1",
            accept={"image/*": [".png", ".jpg", ".jpeg"]},
            max_files=5,
        ),

        rx.button(
            "Upload",
            on_click=UploadState.handle_upload(
                rx.upload_files(upload_id="upload1")
            ),
            loading=UploadState.uploading,
        ),

        rx.foreach(
            UploadState.files,
            lambda f: rx.text(f),
        ),
    )
```

### Login Form

```python
def login_form():
    return rx.card(
        rx.vstack(
            rx.center(
                rx.heading("Sign in to your account", size="6"),
            ),
            rx.vstack(
                rx.text("Email address", size="3", weight="medium"),
                rx.input(
                    placeholder="user@reflex.dev",
                    type="email",
                    size="3",
                ),
            ),
            rx.vstack(
                rx.text("Password", size="3", weight="medium"),
                rx.input(
                    placeholder="Enter your password",
                    type="password",
                    size="3",
                ),
            ),
            rx.button("Sign in", size="3"),
            spacing="6",
        ),
        size="4",
    )
```

## Layout Components

### Basic Layouts

```python
def layout_example():
    return rx.vstack(
        # Vertical stack
        rx.vstack(
            rx.text("Item 1"),
            rx.text("Item 2"),
            rx.text("Item 3"),
            spacing="2",
        ),

        # Horizontal stack
        rx.hstack(
            rx.box("Left", background="red"),
            rx.box("Center", background="green"),
            rx.box("Right", background="blue"),
            spacing="4",
        ),

        # Box with custom styling
        rx.box(
            rx.text("Styled Box"),
            padding="4",
            border_radius="md",
            background="gray",
        ),

        # Center content
        rx.center(
            rx.text("Centered"),
            width="100%",
            height="100px",
        ),

        # Flex container
        rx.flex(
            rx.box("1", flex="1"),
            rx.box("2", flex="2"),
            rx.box("3", flex="1"),
        ),

        # Card
        rx.card(
            rx.vstack(
                rx.heading("Card Title"),
                rx.text("Card content goes here."),
            ),
        ),
    )
```

### All Layout Components

| Component | Description |
|-----------|-------------|
| `rx.vstack` | Vertical stack layout |
| `rx.hstack` | Horizontal stack layout |
| `rx.box` | Custom styled container |
| `rx.center` | Centered content |
| `rx.flex` | Flexbox layouts |
| `rx.grid` | Grid system |
| `rx.container` | Max-width container |
| `rx.card` | Card component |
| `rx.fragment` | Multiple children without wrapper |

## Utility Functions

### Conditional Rendering

```python
def conditional_example():
    return rx.cond(
        State.is_logged_in,
        rx.text("Welcome back!"),
        rx.text("Please log in."),
    )
```

### Browser Events

```python
class EventState(rx.State):
    def show_alert(self):
        return rx.window_alert("Hello from Reflex!")

    def copy_text(self, text: str):
        return rx.set_clipboard(text)

def events_example():
    return rx.vstack(
        # Navigation
        rx.button("Go Home", on_click=rx.redirect("/")),
        rx.button("External", on_click=rx.redirect("https://reflex.dev", is_external=True)),
        rx.button("Back", on_click=rx.back()),

        # Download
        rx.button("Download", on_click=rx.download(url="/file.pdf")),

        # Clipboard
        rx.button("Copy", on_click=EventState.copy_text("Text!")),

        # Alert
        rx.button("Alert", on_click=EventState.show_alert),
    )
```

## Browser JavaScript

Reflex compiles Python to JavaScript, but sometimes you need custom JS for Web APIs or third-party libraries:

```python
import reflex as rx

# Load scripts in <head> of all pages
app = rx.App(
    head_components=[
        rx.script(
            "console.log('App loaded');",
            src="https://cdn.example.com/lib.js",
        ),
    ],
)

# Call JavaScript from event handlers
class BrowserState(rx.State):
    message: str = ""

    def get_scroll_position(self):
        return rx.call_script(
            "return window.scrollY;",
            callback=State.set_scroll_position,
        )

    def set_scroll_position(self, position: float):
        self.message = f"Scrolled to {int(position)}px"
```

**Four ways to execute JavaScript:**
- `rx.script` - Inject inline/external scripts
- `rx.call_script` - Evaluate JS from handlers, get return values
- `_get_hooks` / `_get_custom_code` - Use React hooks in custom components
- `Var.create(_var_is_local=False)` - Frontend-only variables

**See** [`references/reflex-javascript.md`](references/reflex-javascript.md) **for:**
- Browser API access (Geolocation, Clipboard, etc.)
- Third-party library integration
- React hooks patterns (useEffect, useState)
- Frontend-only variables
- Common patterns (scroll, focus, inactivity detection)

## Plugins

Plugins extend Reflex functionality during compilation:

```python
import reflex as rx
from reflex.plugins.sitemap import SitemapPlugin
from reflex.plugins.tailwind import TailwindV4Plugin

config = rx.Config(
    app_name="my_app",
    plugins=[
        # Generate sitemap.xml for SEO
        SitemapPlugin(base_url="https://myapp.com"),
        # Enable Tailwind CSS v4
        TailwindV4Plugin(),
    ],
)
```

**Built-in plugins:**
- `SitemapPlugin` - Auto-generate sitemap.xml
- `TailwindV4Plugin` / `TailwindV3Plugin` - Tailwind CSS integration

**See** [`references/reflex-plugins.md`](references/reflex-plugins.md) **for:**
- All plugin parameters and options
- Creating custom plugins
- Plugin order and management
- Plugin patterns (file generation, asset processing, code transformation)

## CLI Commands

```bash
# Initialize new app
reflex init

# Run development server
reflex run

# Deploy to hosting
reflex deploy

# Export app
reflex export

# Authentication
reflex login
reflex logout

# Database management
reflex db

# Create custom component
reflex component

# Version info
reflex --version
```

## Routing

```python
import reflex as rx

@rx.page(route="/", title="Home")
def home():
    return rx.heading("Welcome to Reflex")

@rx.page(route="/about", title="About")
def about():
    return rx.heading("About Page")

@rx.page(route="/users/[user_id]", title="User Profile")
def user_profile():
    return rx.heading("User Profile")

class State(rx.State):
    current_page: str = "home"

    def navigate_home(self):
        return rx.redirect("/")

    def navigate_about(self):
        return rx.redirect("/about")
```

## App Structure

```python
import reflex as rx

# Define state
class State(rx.State):
    count: int = 0

    def increment(self):
        self.count += 1

# Define pages
@rx.page(route="/")
def index():
    return rx.vstack(
        rx.heading("Counter App"),
        rx.text(f"Count: {State.count}"),
        rx.button("Increment", on_click=State.increment),
    )

# Create app
app = rx.App()
```

## Best Practices

### State Management

1. **Use type hints** for all state variables
2. **Computed vars** for derived values
3. **ComponentState** for reusable components
4. **Yield** in long-running events for UI updates
5. **Background events** for async operations

### Performance

1. **Use `@rx.cached_var`** for expensive computations
2. **Limit state size** - only store what's needed for UI
3. **Use pagination** for large data tables
4. **Avoid deep nesting** of components

### Code Organization

1. **Separate concerns** - state, pages, components
2. **Use ComponentState** for reusable pieces
3. **Keep event handlers simple**
4. **Use computed vars** for complex logic

### Deployment

1. **Use environment variables** for configuration
2. **Set `frontend_only=True`** for static hosting
3. **Test with `reflex run`** before deploying
4. **Use `reflex db`** for database migrations

## Common Patterns

### Pattern: Loading State

```python
class DataState(rx.State):
    data: list = []
    loading: bool = False
    error: str = ""

    @rx.event(background=True)
    async def fetch_data(self):
        self.loading = True
        self.error = ""
        yield

        try:
            # Fetch data
            self.data = await fetch_from_api()
        except Exception as e:
            self.error = str(e)
        finally:
            self.loading = False
```

### Pattern: Form Validation

```python
class FormState(rx.State):
    username: str = ""
    email: str = ""

    @rx.var
    def is_valid(self) -> bool:
        return len(self.username) >= 3 and "@" in self.email

    def submit(self):
        if not self.is_valid:
            return rx.window_alert("Please fix errors")
        # Submit form
```

### Pattern: Pagination

```python
class PaginatedState(rx.State):
    items: list = []
    page: int = 0
    page_size: int = 10

    @rx.var
    def total_pages(self) -> int:
        return len(self.items) // self.page_size

    @rx.var
    def current_items(self) -> list:
        start = self.page * self.page_size
        end = start + self.page_size
        return self.items[start:end]

    def next_page(self):
        if self.page < self.total_pages - 1:
            self.page += 1

    def prev_page(self):
        if self.page > 0:
            self.page -= 1
```

## Resources

- **references/**: Comprehensive documentation on framework, vars, events, and components
  - `reflex-framework.md`: Installation, configuration, CLI, deployment
  - `reflex-vars-comprehensive.md`: Complete vars guide with operations and custom types
  - `reflex-events-comprehensive.md`: Event handling, actions, and background tasks
  - `reflex-plugins.md`: Plugins system, built-in plugins, custom plugin creation
  - `reflex-javascript.md`: Browser JavaScript integration, React hooks, third-party libraries
  - `vars-guide.md`: Quick reference for var operations
  - `events-guide.md`: Quick reference for event actions
  - `components-guide.md`: Complete component library reference
- **examples/**: Complete app examples and component patterns
  - `counter-app.md`: Simple counter with state management
  - `dashboard-app.md`: Full dashboard with charts and tables
  - `form-validation.md`: Real-time form validation example
  - `real-time-collaboration.md`: Shared state for multiplayer features
  - `chart-dashboard.md`: Data visualization with multiple chart types
- **assets/**: Templates, config files, sample code
  - `rxconfig.py`: App configuration template
  - `.env.example`: Environment variables template
  - `Dockerfile.railway`: Multi-stage Dockerfile for Railway deployment
  - `Caddyfile.railway`: Caddy web server config for Railway
  - `Dockerfile.render`: Multi-stage Dockerfile for Render deployment
  - `Caddyfile.render`: Caddy web server config for Render
  - `README.md`: Asset documentation
- **scripts/**: Utility scripts for Reflex development

### Official Documentation

- [Reflex Documentation](https://reflex.dev/docs)
- [Component Library](https://reflex.dev/docs/library)
- [API Reference](https://reflex.dev/docs/api-reference)
- [GitHub](https://github.com/reflex-dev/reflex)

### Key Topics Covered

- State management (base, component, shared)
- Vars (base, computed, custom types, operations)
- Events (setters, yield, chaining, background, actions)
- Charts (Recharts, Plotly, Matplotlib)
- Tables and data display
- Forms and user input
- Layout components
- CLI commands and deployment
- Real-time collaboration with SharedState
- Form validation patterns
- Dashboard and data visualization
