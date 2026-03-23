# Reflex Vars Reference

Comprehensive guide to working with vars (variables) in Reflex state management.

## Base Vars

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

### Var Rules

| Rule | Description |
|------|-------------|
| Type annotation required | All vars must have type hints |
| JSON serializable | Must be convertible to/from JSON |
| Reactive changes | UI updates automatically when var changes |
| Thread-safe | Vars are safely accessed from event handlers |

## Computed Vars

### @rx.var

Auto-updating computed properties:

```python
class ShoppingCart(rx.State):
    items: List[Dict[str, float]] = []
    tax_rate: float = 0.08

    @rx.var
    def subtotal(self) -> float:
        return sum(item.get("price", 0) for item in self.items)
```

### @rx.cached_var

For expensive computations:

```python
class DataState(rx.State):
    raw_data: List[Dict] = []

    @rx.cached_var
    def processed_data(self) -> List[Dict]:
        # Cached until dependencies change
        return [process(item) for item in self.raw_data]
```

## Var Operations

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

## Custom Vars Comparison

| Approach | Pros | Cons | Use Case |
|----------|------|------|----------|
| Dataclass | Built-in methods, type-safe | Verbose for simple cases | Complex nested data |
| TypedDict | Simple syntax, dict-like | No validation | Simple structured data |
| Pydantic | Validation, serialization | Extra dependency | API data, user input |
