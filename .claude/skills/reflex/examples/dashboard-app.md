# Dashboard App Example

A comprehensive dashboard with charts, tables, and statistics.

## Full Code

```python
import reflex as rx
from typing import List, Dict

# State
class DashboardState(rx.State):
    # Data
    sales_data: List[Dict] = [
        {"month": "Jan", "sales": 4000, "profit": 2400},
        {"month": "Feb", "sales": 3000, "profit": 1398},
        {"month": "Mar", "sales": 2000, "profit": 9800},
        {"month": "Apr", "sales": 2780, "profit": 3908},
        {"month": "May", "sales": 1890, "profit": 4800},
        {"month": "Jun", "sales": 2390, "profit": 3800},
    ]

    customers: List[List] = [
        ["John Doe", "john@example.com", "Active"],
        ["Jane Smith", "jane@example.com", "Active"],
        ["Bob Johnson", "bob@example.com", "Inactive"],
        ["Alice Brown", "alice@example.com", "Active"],
    ]

    # Computed stats
    @rx.var
    def total_sales(self) -> float:
        return sum(item["sales"] for item in self.sales_data)

    @rx.var
    def total_profit(self) -> float:
        return sum(item["profit"] for item in self.sales_data)

    @rx.var
    def active_customers(self) -> int:
        return sum(1 for c in self.customers if c[2] == "Active")

    @rx.var
    def profit_margin(self) -> float:
        if self.total_sales == 0:
            return 0
        return (self.total_profit / self.total_sales) * 100

    # Loading state
    loading: bool = False

    @rx.event(background=True)
    async def refresh_data(self):
        self.loading = True
        yield
        import asyncio
        await asyncio.sleep(1)
        # Simulate data refresh
        self.loading = False

# Components
def stat_card(title: str, value: str, color: str) -> rx.Component:
    return rx.card(
        rx.vstack(
            rx.text(title, size="3", color="gray"),
            rx.text(value, size="6", weight="bold", color=color),
            spacing="1",
            align="start",
        ),
        size="3",
    )

def sales_chart() -> rx.Component:
    return rx.card(
        rx.vstack(
            rx.heading("Sales Overview", size="5"),
            rx.recharts.area_chart(
                rx.recharts.area(
                    data_key="sales",
                    stroke=rx.color("accent", 9),
                    fill=rx.color("accent", 8),
                ),
                rx.recharts.area(
                    data_key="profit",
                    stroke=rx.color("plum", 9),
                    fill=rx.color("plum", 8),
                ),
                rx.recharts.x_axis(data_key="month"),
                rx.recharts.y_axis(),
                rx.recharts.graphing_tooltip(),
                data=DashboardState.sales_data,
                width="100%",
                height=300,
            ),
            spacing="4",
        ),
        size="3",
    )

def customers_table() -> rx.Component:
    return rx.card(
        rx.vstack(
            rx.heading("Recent Customers", size="5"),
            rx.data_table(
                data=DashboardState.customers,
                columns=["Name", "Email", "Status"],
                search=True,
                sort=True,
                pagination=True,
            ),
            spacing="4",
        ),
        size="3",
    )

# Page
@rx.page(route="/", title="Dashboard")
def dashboard():
    return rx.box(
        rx.vstack(
            # Header
            rx.hstack(
                rx.heading("Analytics Dashboard", size="8"),
                rx.button(
                    "Refresh",
                    on_click=DashboardState.refresh_data,
                    loading=DashboardState.loading,
                ),
                justify="between",
                align="center",
                width="100%",
            ),

            # Stats cards
            rx.grid(
                stat_card(
                    "Total Sales",
                    f"${DashboardState.total_sales:,.0f}",
                    "green"
                ),
                stat_card(
                    "Total Profit",
                    f"${DashboardState.total_profit:,.0f}",
                    "blue"
                ),
                stat_card(
                    "Profit Margin",
                    f"{DashboardState.profit_margin:.1f}%",
                    "purple"
                ),
                stat_card(
                    "Active Customers",
                    str(DashboardState.active_customers),
                    "orange"
                ),
                columns="4",
                spacing="4",
            ),

            # Charts and tables
            rx.grid(
                sales_chart(),
                customers_table(),
                columns="2",
                spacing="4",
            ),
            spacing="6",
            padding="6",
        ),
        background="var(--gray-3)",
        min_height="100vh",
    )

# App
app = rx.App()
app.add_page(dashboard)
```

## Features Demonstrated

1. **Multiple computed vars** - Sales totals, profit margin, active customers
2. **Background events** - Async data refresh with loading state
3. **Recharts integration** - Area chart with multiple series
4. **Data table** - With search, sort, and pagination
5. **Reusable components** - `stat_card` function
6. **Grid layouts** - Responsive grid for stats cards
7. **Conditional styling** - Color-coded statistics
8. **Responsive design** - Mobile-friendly layout

## Running the App

```bash
# Save as dashboard_app.py
reflex init
reflex run
```

Open http://localhost:3000 to see the dashboard.
