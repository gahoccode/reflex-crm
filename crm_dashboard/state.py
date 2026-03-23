"""State management and mock data for CRM Dashboard.

Contains all data generators (seeded for reproducibility) and the
CRMState class with computed vars for KPIs and event handlers.
"""

import random
from datetime import datetime, timedelta

import reflex as rx

# Pipeline stages - used across components
STAGES = [
    "Lead", "Qualified", "Proposal",
    "Negotiation", "Closed Won", "Closed Lost",
]


def _generate_monthly_revenue() -> list[dict[str, object]]:
    """Generate 12 months of revenue data for the bar chart.

    Returns:
        List of dicts with keys: month, revenue, target.
        X-axis shows Jan through Dec (12 months).
    """
    months = [
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
    ]
    rng = random.Random(42)
    data: list[dict[str, object]] = []
    for month in months:
        revenue = rng.randint(80_000, 200_000)
        target = rng.randint(100_000, 180_000)
        data.append({
            "month": month,
            "revenue": revenue,
            "target": target,
        })
    return data


def _generate_sales_trend() -> list[dict[str, object]]:
    """Generate daily sales trend data for the line chart.

    Returns:
        List of dicts with keys: date (MM/DD), sales, leads.
        X-axis shows last 30 days.
    """
    rng = random.Random(43)
    base_date = datetime(2026, 2, 21)
    data: list[dict[str, object]] = []
    for i in range(30):
        d = base_date - timedelta(days=29 - i)
        data.append({
            "date": d.strftime("%m/%d"),
            "sales": rng.randint(2_000, 15_000),
            "leads": rng.randint(5, 30),
        })
    return data


def _generate_revenue_by_source() -> list[dict[str, object]]:
    """Generate revenue breakdown by source for the pie chart.

    Returns:
        List of dicts with keys: name, value.
        Only the most recent period is visualised.
    """
    rng = random.Random(44)
    sources = ["Direct", "Referral", "Website", "Partner", "Social"]
    return [
        {"name": src, "value": rng.randint(20_000, 120_000)}
        for src in sources
    ]


def _generate_pipeline_data() -> list[dict[str, object]]:
    """Generate pipeline value data by stage for the area chart.

    Returns:
        List of dicts with keys: stage, value.
        Values decrease through the funnel stages.
    """
    rng = random.Random(45)
    stages = ["Lead", "Qualified", "Proposal", "Negotiation", "Closed Won"]
    base_value = 500_000
    data: list[dict[str, object]] = []
    for stage in stages:
        base_value = int(base_value * rng.uniform(0.55, 0.85))
        data.append({"stage": stage, "value": base_value})
    return data


def _generate_deals() -> list[dict[str, object]]:
    """Generate 15 recent deal records for the deals table.

    Returns:
        List of dicts with keys: name, company, value (int), value_display, stage, date, rep.
    """
    rng = random.Random(46)
    deal_names = [
        "Enterprise License", "Cloud Migration", "API Integration",
        "Data Analytics Suite", "Security Audit", "Platform Upgrade",
        "Consulting Package", "Training Program", "Support Contract",
        "Custom Development", "Infrastructure Setup", "SaaS Subscription",
        "Compliance Review", "Mobile App Project", "DevOps Pipeline",
    ]
    companies = [
        "Acme Corp", "TechFlow Inc", "DataVault Ltd", "CloudNine Systems",
        "InnovateTech", "PrimeSoft", "NexGen Solutions", "BlueWave Digital",
        "CoreLogic", "VertexAI", "SwiftOps", "GreenField Corp",
        "AlphaNet", "BrightPath", "QuantumLeap",
    ]
    reps = [
        "Alice Chen", "Bob Martinez", "Carol Singh",
        "David Kim", "Eva Nguyen",
    ]
    base_date = datetime(2026, 2, 21)
    deals: list[dict[str, object]] = []
    for i in range(15):
        d = base_date - timedelta(days=rng.randint(0, 60))
        value = rng.randint(5_000, 150_000)
        deals.append({
            "name": deal_names[i],
            "company": companies[i],
            "value": value,
            "value_display": f"${value:,}",
            "stage": rng.choice(STAGES),
            "date": d.strftime("%Y-%m-%d"),
            "rep": rng.choice(reps),
        })
    return deals


class CRMState(rx.State):
    """Main application state for CRM dashboard."""

    monthly_revenue: list[dict[str, object]] = _generate_monthly_revenue()
    sales_trend: list[dict[str, object]] = _generate_sales_trend()
    revenue_by_source: list[dict[str, object]] = _generate_revenue_by_source()
    pipeline_data: list[dict[str, object]] = _generate_pipeline_data()
    deals: list[dict[str, object]] = _generate_deals()
    active_page: str = "Dashboard"

    @rx.var
    def total_revenue(self) -> str:
        """Sum of all monthly revenue, formatted as currency."""
        total = sum(int(m["revenue"]) for m in self.monthly_revenue)
        return f"${total:,}"

    @rx.var
    def deals_closed(self) -> int:
        """Count of deals with stage 'Closed Won'."""
        return len([d for d in self.deals if d["stage"] == "Closed Won"])

    @rx.var
    def conversion_rate(self) -> str:
        """Percentage of deals that are 'Closed Won'."""
        if not self.deals:
            return "0%"
        rate = (self.deals_closed / len(self.deals)) * 100
        return f"{rate:.1f}%"

    @rx.var
    def avg_deal_size(self) -> str:
        """Average value of all deals, formatted as currency."""
        if not self.deals:
            return "$0"
        total = sum(int(d["value"]) for d in self.deals)
        avg = total // len(self.deals)
        return f"${avg:,}"

    @rx.var
    def recent_deals(self) -> list[dict[str, object]]:
        """Last 10 deals sorted by date descending."""
        sorted_deals = sorted(
            self.deals, key=lambda d: d["date"], reverse=True
        )
        return sorted_deals[:10]

    @rx.event
    def set_active_page(self, page: str) -> None:
        """Update the active sidebar page."""
        self.active_page = page
