"""Reusable UI components for CRM Dashboard."""

from crm_dashboard.components.sidebar import sidebar
from crm_dashboard.components.stats import stats_row
from crm_dashboard.components.charts import charts_grid
from crm_dashboard.components.table import deals_table

__all__ = ["sidebar", "stats_row", "charts_grid", "deals_table"]
