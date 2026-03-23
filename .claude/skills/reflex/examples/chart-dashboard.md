# Chart Dashboard Example

Complete example of a data dashboard with multiple chart types in Reflex.

## State with Data

```python
import reflex as rx
from typing import List
import plotly.graph_objects as go

class DashboardState(rx.State):
    """Dashboard state with sample data."""

    # Sample sales data
    sales_data: List[dict] = [
        {"month": "Jan", "sales": 4000, "profit": 2400},
        {"month": "Feb", "sales": 3000, "profit": 1398},
        {"month": "Mar", "sales": 2000, "profit": 9800},
        {"month": "Apr", "sales": 2780, "profit": 3908},
        {"month": "May", "sales": 1890, "profit": 4800},
        {"month": "Jun", "sales": 2390, "profit": 3800},
    ]

    # Category distribution data
    category_data: List[dict] = [
        {"name": "Electronics", "value": 400, "color": "#8884d8"},
        {"name": "Clothing", "value": 300, "color": "#82ca9d"},
        {"name": "Home", "value": 300, "color": "#ffc658"},
        {"name": "Books", "value": 200, "color": "#ff7300"},
    ]

    # Performance metrics
    total_sales: float = 0.0
    total_profit: float = 0.0
    profit_margin: float = 0.0

    @rx.var
    def total_sales(self) -> float:
        """Calculate total sales."""
        return sum(item.get("sales", 0) for item in self.sales_data)

    @rx.var
    def total_profit(self) -> float:
        """Calculate total profit."""
        return sum(item.get("profit", 0) for item in self.sales_data)

    @rx.var
    def profit_margin(self) -> float:
        """Calculate profit margin percentage."""
        if self.total_sales == 0:
            return 0.0
        return (self.total_profit / self.total_sales) * 100

    @rx.var
    def best_month(self) -> str:
        """Get the best performing month."""
        if not self.sales_data:
            return "N/A"
        best = max(self.sales_data, key=lambda x: x.get("sales", 0))
        return best["month"]

    @rx.var
    def area_chart(self) -> go.Figure:
        """Create Plotly area chart."""
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=[item["month"] for item in self.sales_data],
            y=[item["sales"] for item in self.sales_data],
            fill='tozeroy',
            name='Sales',
            line_color='rgb(67, 62, 160)',
        ))
        fig.update_layout(
            title="Sales Over Time",
            xaxis_title="Month",
            yaxis_title="Sales ($)",
            hovermode='x unified',
        )
        return fig

    @rx.var
    def bar_chart(self) -> go.Figure:
        """Create Plotly bar chart."""
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=[item["month"] for item in self.sales_data],
            y=[item["profit"] for item in self.sales_data],
            name='Profit',
            marker_color='rgb(26, 118, 172)',
        ))
        fig.update_layout(
            title="Profit by Month",
            xaxis_title="Month",
            yaxis_title="Profit ($)",
        )
        return fig
```

## KPI Cards Component

```python
def kpi_card(title: str, value: str | float, icon: str, color: str):
    """Create a KPI card component."""

    return rx.card(
        rx.hstack(
            rx.box(
                rx.icon(icon, size=24),
                background=color,
                color="white",
                padding="1em",
                border_radius="md",
            ),
            rx.vstack(
                rx.text(title, color="gray", size="1"),
                rx.heading(
                    value,
                    size="5",
                    margin_top="-0.5em",
                ),
                spacing="1",
                align="start",
            ),
            spacing="3",
            align="center",
        ),
        padding="1.5em",
    )

def kpi_row():
    """Create a row of KPI cards."""

    return rx.grid(
        kpi_card(
            "Total Sales",
            f"${DashboardState.total_sales:,.0f}",
            "dollar-sign",
            rx.color("blue", 9),
        ),
        kpi_card(
            "Total Profit",
            f"${DashboardState.total_profit:,.0f}",
            "trending-up",
            rx.color("green", 9),
        ),
        kpi_card(
            "Profit Margin",
            f"{DashboardState.profit_margin:.1f}%",
            "percent",
            rx.color("purple", 9),
        ),
        kpi_card(
            "Best Month",
            DashboardState.best_month,
            "calendar",
            rx.color("orange", 9),
        ),
        columns="4",
        spacing="4",
    )
```

## Charts Component

```python
def charts_row():
    """Create a row of charts."""

    return rx.grid(
        # Sales Area Chart (Recharts)
        rx.card(
            rx.vstack(
                rx.heading("Sales Trend", size="4"),
                rx.recharts.area_chart(
                    rx.recharts.area(
                        data_key="sales",
                        stroke=rx.color("blue", 9),
                        fill=rx.color("blue", 3),
                    ),
                    rx.recharts.x_axis(data_key="month"),
                    rx.recharts.y_axis(),
                    rx.recharts.graphing_tooltip(),
                    data=DashboardState.sales_data,
                    width="100%",
                    height=250,
                ),
                spacing="3",
            ),
        ),

        # Profit Bar Chart (Recharts)
        rx.card(
            rx.vstack(
                rx.heading("Profit by Month", size="4"),
                rx.recharts.bar_chart(
                    rx.recharts.bar(
                        data_key="profit",
                        fill=rx.color("green", 9),
                    ),
                    rx.recharts.x_axis(data_key="month"),
                    rx.recharts.y_axis(),
                    rx.recharts.graphing_tooltip(),
                    data=DashboardState.sales_data,
                    width="100%",
                    height=250,
                ),
                spacing="3",
            ),
        ),

        columns="2",
        spacing="4",
    )
```

## Pie Chart Component

```python
def category_distribution():
    """Category distribution pie chart."""

    return rx.card(
        rx.vstack(
            rx.heading("Sales by Category", size="4"),
            rx.recharts.pie_chart(
                rx.foreach(
                    DashboardState.category_data,
                    lambda category: rx.recharts.pie(
                        data=DashboardState.category_data,
                        data_key="value",
                        name_key="name",
                        cx="50%",
                        cy="50%",
                        outer_radius="80%",
                        fill=category["color"],
                    ),
                ),
                rx.recharts.graphing_tooltip(),
                width="100%",
                height=300,
            ),
            rx.hstack(
                rx.foreach(
                    DashboardState.category_data,
                    lambda category: rx.hstack(
                        rx.box(
                            width="12px",
                            height="12px",
                            background=category["color"],
                            border_radius="sm",
                        ),
                        rx.text(category["name"], size="2"),
                        spacing="2",
                        align="center",
                    ),
                ),
                spacing="4",
                wrap="wrap",
            ),
            spacing="4",
        ),
    )
```

## Plotly Charts Component

```python
def plotly_charts():
    """Advanced charts using Plotly."""

    return rx.grid(
        # Plotly Area Chart
        rx.card(
            rx.vstack(
                rx.heading("Sales Analysis (Plotly)", size="4"),
                rx.plotly(
                    data=DashboardState.area_chart,
                    use_resize_handler=True,
                ),
                spacing="3",
            ),
        ),

        # Plotly Bar Chart
        rx.card(
            rx.vstack(
                rx.heading("Profit Analysis (Plotly)", size="4"),
                rx.plotly(
                    data=DashboardState.bar_chart,
                    use_resize_handler=True,
                ),
                spacing="3",
            ),
        ),

        columns="2",
        spacing="4",
    )
```

## Main Dashboard Page

```python
@rx.page(route="/dashboard", title="Analytics Dashboard")
def dashboard_page():
    """Main dashboard page."""

    return rx.vstack(
        # Header
        rx.hstack(
            rx.heading("Analytics Dashboard", size="8"),
            rx.spacer(),
            rx.button(
                "Refresh",
                rx.icon("refresh-cw", size=16),
                variant="soft",
            ),
            align="center",
            width="100%",
            margin_bottom="1em",
        ),

        # KPI Cards
        kpi_row(),

        # Charts Row 1
        charts_row(),

        # Category Distribution
        category_distribution(),

        # Plotly Charts
        plotly_charts(),

        spacing="6",
        padding="2em",
        width="100%",
        max_width="1400px",
    )
```

## Responsive Layout

```python
def responsive_dashboard():
    """Responsive dashboard layout."""

    return rx.box(
        rx.vstack(
            # Mobile header
            rx.hstack(
                rx.heading("Dashboard", size="6"),
                rx.icon("menu", size=24),
                justify="between",
                width="100%",
                display=["flex", "flex", "none"],
            ),

            # KPI Cards (responsive grid)
            rx.grid(
                kpi_card("Sales", "$10,000", "dollar-sign", "blue"),
                kpi_card("Profit", "$5,000", "trending-up", "green"),
                kpi_card("Margin", "50%", "percent", "purple"),
                kpi_card("Best", "Jun", "calendar", "orange"),
                columns=["1", "2", "4"],  # 1 col mobile, 2 tablet, 4 desktop
                spacing="4",
            ),

            # Charts (responsive)
            rx.grid(
                rx.card("Chart 1"),
                rx.card("Chart 2"),
                columns=["1", "2"],  # 1 col mobile, 2+ desktop
                spacing="4",
            ),

            spacing="6",
            padding="1em",
            width="100%",
        ),
    )
```

## Interactive Dashboard

```python
class InteractiveDashboardState(DashboardState):
    """Interactive dashboard with filters."""

    selected_month: str = "All"
    selected_category: str = "All"

    @rx.var
    def filtered_sales_data(self) -> List[dict]:
        """Filter sales data by selected month."""
        if self.selected_month == "All":
            return self.sales_data
        return [
            item for item in self.sales_data
            if item["month"] == self.selected_month
        ]

    @rx.var
    def months(self) -> List[str]:
        """Get list of unique months."""
        return ["All"] + [item["month"] for item in self.sales_data]

    def set_month(self, month: str):
        """Set the selected month filter."""
        self.selected_month = month

def interactive_filters():
    """Filter controls for dashboard."""

    return rx.hstack(
        rx.text("Filter by month:", weight="medium"),
        rx.select(
            InteractiveDashboardState.months,
            placeholder="Select month",
            default_value="All",
            on_change=InteractiveDashboardState.set_month,
            size="2",
        ),
        rx.badge(
            f"Showing: {InteractiveDashboardState.selected_month}",
            color_scheme="blue",
        ),
        spacing="3",
        align="center",
    )
```

## Key Features

1. **Multiple chart types**: Area, bar, pie charts using Recharts
2. **Plotly integration**: Advanced interactive charts
3. **KPI cards**: Key performance indicators
4. **Responsive layout**: Adapts to screen size
5. **Computed metrics**: Auto-calculated from data
6. **Interactive filters**: Filter data by criteria
7. **Visual hierarchy**: Clear information architecture

## Extension Ideas

- Add date range picker
- Implement data export (CSV, Excel)
- Add drill-down to detailed views
- Real-time data refresh with WebSocket
- Custom color themes
- Chart type toggle
- Annotations and markers
- Comparative periods (YoY, MoM)
