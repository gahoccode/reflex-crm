# Reflex Vars Comprehensive Reference

Complete guide to working with vars (variables) in Reflex state management.

## Table of Contents

1. [Base Vars](#base-vars)
2. [Computed Vars](#computed-vars)
3. [Var Operations](#var-operations)
4. [Custom Vars](#custom-vars)

---

## Base Vars

Base vars are the fundamental state variables defined in your `rx.State` class. They require type annotations and can have default values.

### Defining Base Vars

```python
import reflex as rx
from typing import List, Dict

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

    # Complex types (using dataclass, Pydantic, etc.)
    user: dict = {}
```

### Referencing Vars in Components

Vars are referenced using the `StateClassName.variable_name` syntax:

```python
class MyState(rx.State):
    count: int = 0
    color: str = "red"

def counter():
    return rx.hstack(
        # Pass var as prop
        rx.heading("Count: ", color=MyState.color),

        # Pass var as child
        rx.heading(MyState.count),

        # Use var in conditional
        rx.cond(
            MyState.count > 10,
            rx.text("Count is high!"),
        ),
    )
```

### Type-Supported Base Vars

| Type | Example | Default Value |
|------|---------|---------------|
| `int` | `count: int = 0` | `0` |
| `str` | `name: str = ""` | `""` |
| `bool` | `active: bool = False` | `False` |
| `float` | `price: float = 0.0` | `0.0` |
| `List[T]` | `items: List[str] = []` | `[]` |
| `Dict[K, V]` | `data: Dict[str, int] = {}` | `{}` |
| `Tuple` | `coords: Tuple[int, int] = (0, 0)` | `(0, 0)` |
| `None` | `optional: str = None` | `None` |

### Auto-Generated Setters

For each base var, Reflex automatically generates a setter method:

```python
class FormState(rx.State):
    username: str = ""
    email: str = ""

# Auto-generated methods:
# FormState.set_username(value: str)
# FormState.set_email(value: str)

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

### Var Rules

| Rule | Description |
|------|-------------|
| Type annotation required | All vars must have type hints |
| JSON serializable | Must be convertible to/from JSON |
| Reactive changes | UI updates automatically when var changes |
| Thread-safe | Vars are safely accessed from event handlers |

---

## Computed Vars

Computed vars (also called computed properties) derive their values from other vars using the `@rx.var` decorator. They automatically recompute when dependencies change.

### Basic Computed Var

```python
class TodoState(rx.State):
    items: List[str] = []

    @rx.var
    def item_count(self) -> int:
        return len(self.items)

def todo_app():
    return rx.vstack(
        rx.text(f"Total: {TodoState.item_count}"),  # Auto-updates
        rx.button("Add Item", on_click=lambda: TodoState.items.append("New")),
    )
```

### Computed Var for Validation

```python
class FormState(rx.State):
    username: str = ""
    email: str = ""
    password: str = ""

    @rx.var
    def is_valid(self) -> bool:
        return (
            len(self.username) >= 3 and
            "@" in self.email and
            len(self.password) >= 8
        )

def form():
    return rx.vstack(
        rx.input(
            value=FormState.username,
            on_change=FormState.set_username,
        ),
        rx.input(
            value=FormState.email,
            on_change=FormState.set_email,
            type="email",
        ),
        rx.input(
            value=FormState.password,
            on_change=FormState.set_password,
            type="password",
        ),
        rx.button(
            "Submit",
            disabled=~FormState.is_valid,  # Updates with input
        ),
    )
```

### Computed Var with Multiple Dependencies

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

Use `@rx.cached_var` for expensive computations that don't need to update on every dependency change:

```python
class DataState(rx.State):
    raw_data: List[Dict] = []

    @rx.cached_var
    def processed_data(self) -> List[Dict]:
        # Expensive operation - cached until dependencies change
        return [process(item) for item in self.raw_data]
```

### Computed Var vs Method

| Feature | Computed Var (`@rx.var`) | Regular Method |
|---------|-------------------------|---------------|
| UI Updates | Automatic | Manual |
| Caching | No | No |
| Dependencies | Tracked automatically | Not tracked |
| Use Case | Display values | Event handlers |

---

## Var Operations

Var operations allow you to perform transformations and comparisons on vars directly in your components, without creating computed vars.

### Mathematical Operations

```python
class MathState(rx.State):
    count: int = 0
    price: float = 19.99

def math_operations():
    return rx.vstack(
        # Addition
        rx.text(f"Count + 1: {MathState.count + 1}"),

        # Multiplication
        rx.text(f"Price * 2: {MathState.price * 2}"),

        # Modulo for even/odd check
        rx.cond(
            MathState.count % 2 == 0,
            rx.text("Even"),
            rx.text("Odd"),
        ),
    )
```

### Comparison Operations

```python
class CompareState(rx.State):
    value: int = 5
    threshold: int = 10

def comparisons():
    return rx.vstack(
        # Greater than
        rx.cond(
            CompareState.value > CompareState.threshold,
            rx.text("Above threshold"),
            rx.text("Below threshold"),
        ),

        # Equality check
        rx.cond(
            CompareState.value == 5,
            rx.text("Exactly five"),
        ),

        # Not equals
        rx.cond(
            CompareState.value != 0,
            rx.text("Not zero"),
        ),
    )
```

### String Operations

```python
class StringState(rx.State):
    name: str = "reflex"

def string_operations():
    return rx.vstack(
        # Length
        rx.text(f"Length: {StringState.name.length()}"),

        # Convert to string for display
        rx.text(StringState.name.to_string()),
    )
```

### String Operations (Computed Var Approach)

```python
class StringState(rx.State):
    text: str = "Hello World"

    @rx.var
    def uppercase(self) -> str:
        return self.text.upper()

    @rx.var
    def lowercase(self) -> str:
        return self.text.lower()

    @rx.var
    def reversed_text(self) -> str:
        return self.text[::-1]

    @rx.var
    def word_count(self) -> int:
        return len(self.text.split())
```

### List Operations

```python
class ListState(rx.State):
    items: List[str] = ["apple", "banana", "cherry"]

def list_operations():
    return rx.vstack(
        # Length
        rx.text(f"Count: {ListState.items.length()}"),

        # Index access
        rx.text(f"First: {ListState.items[0]}"),
    )
```

### Common Var Operations

| Operation | Syntax | Example |
|-----------|--------|---------|
| Addition | `var + value` | `State.count + 1` |
| Subtraction | `var - value` | `State.count - 1` |
| Multiplication | `var * value` | `State.price * 1.1` |
| Division | `var / value` | `State.total / 2` |
| Modulo | `var % value` | `State.count % 2` |
| Power | `var ** value` | `State.base ** 2` |
| Equals | `var == value` | `State.count == 10` |
| Not Equals | `var != value` | `State.name != ""` |
| Greater | `var > value` | `State.age > 18` |
| Less | `var < value` | `State.score < 100` |
| Greater/Equal | `var >= value` | `State.price >= 0` |
| Less/Equal | `var <= value` | `State.stock <= 10` |
| Negation | `~var` (bool only) | `~State.is_active` |
| String Length | `var.length()` | `State.name.length()` |
| To String | `var.to_string()` | `State.count.to_string()` |
| Index Access | `var[index]` | `State.items[0]` |

---

## Custom Vars

Custom vars extend Reflex's state system with complex data types using dataclasses, TypedDict, or Pydantic models.

### Dataclass Custom Vars (Recommended)

```python
import reflex as rx
import dataclasses
from typing import TypedDict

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

    def set_input_text(self, value: str):
        self.input_text = value

    @rx.event
    def translate(self):
        # Simulate translation
        self.current_translation.original_text = self.input_text
        self.current_translation.translated_text = "Hello World"

def translation_example():
    return rx.vstack(
        rx.input(
            on_blur=TranslationState.set_input_text,
            default_value=TranslationState.input_text,
            placeholder="Text to translate...",
        ),
        rx.button("Translate", on_click=TranslationState.translate),
        rx.text(TranslationState.current_translation.translated_text),
    )
```

### TypedDict Custom Vars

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
        rx.text(UserState.current_user["email"]),
        rx.cond(
            UserState.current_user["active"],
            rx.text("Active User"),
        ),
    )
```

### Pydantic Model Custom Vars

```python
from pydantic import BaseModel, Field

class Product(BaseModel):
    id: int
    name: str
    price: float = Field(ge=0)
    in_stock: bool = True

    class Config:
        json_encoders = {
            float: lambda v: round(v, 2)
        }

class ProductState(rx.State):
    product: Product = Product(
        id=1,
        name="Widget",
        price=19.99,
        in_stock=True,
    )

def product_display():
    return rx.vstack(
        rx.heading(ProductState.product.name),
        rx.text(f"Price: ${ProductState.product.price}"),
        rx.cond(
            ProductState.product.in_stock,
            rx.text("In Stock", color="green"),
            rx.text("Out of Stock", color="red"),
        ),
    )
```

### Nested Custom Vars

```python
@dataclasses.dataclass
class Address:
    street: str
    city: str
    country: str

@dataclasses.dataclass
class Person:
    name: str
    email: str
    address: Address

class PersonState(rx.State):
    person: Person = Person(
        name="Jane Doe",
        email="jane@example.com",
        address=Address(
            street="123 Main St",
            city="Springfield",
            country="USA"
        )
    )

def person_display():
    return rx.vstack(
        rx.text(PersonState.person.name),
        rx.text(PersonState.person.address.street),
        rx.text(PersonState.person.address.city),
    )
```

### Custom Var Methods

Custom var classes can include methods for logic:

```python
@dataclasses.dataclass
class Cart:
    items: list = dataclasses.field(default_factory=list)

    def add_item(self, item: dict):
        self.items.append(item)

    def remove_item(self, index: int):
        if 0 <= index < len(self.items):
            self.items.pop(index)

    @property
    def total(self) -> float:
        return sum(item.get("price", 0) for item in self.items)

class CartState(rx.State):
    cart: Cart = Cart()

    @rx.event
    def add_product(self):
        self.cart.add_item({"name": "Product", "price": 9.99})

    @rx.event
    def remove_product(self, index: int):
        self.cart.remove_item(index)

    @rx.var
    def cart_total(self) -> float:
        return self.cart.total
```

### Custom Var Serialization

Custom vars must be JSON serializable:

```python
import json

# Works - JSON serializable types
@dataclasses.dataclass
class ValidData:
    name: str
    count: int
    items: list
    config: dict

# Doesn't work - non-serializable types
@dataclasses.dataclass
class InvalidData:
    connection: object  # Objects can't be serialized
    file_handle: file   # Files can't be serialized
```

### Custom Var Comparison

| Approach | Pros | Cons | Use Case |
|----------|------|------|----------|
| Dataclass | Built-in methods, type-safe | Verbose for simple cases | Complex nested data |
| TypedDict | Simple syntax, dict-like | No validation | Simple structured data |
| Pydantic | Validation, serialization | Extra dependency | API data, user input |

---

## Resources

- [Reflex Vars Documentation](https://reflex.dev/docs/state/vars)
- [Computed Properties](https://reflex.dev/docs/state/computed-vars)
- [Custom Vars](https://reflex.dev/docs/vars/custom-vars)
- [Var Operations](https://reflex.dev/docs/vars/var-operations)
