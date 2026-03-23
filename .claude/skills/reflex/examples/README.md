# Reflex Examples

This directory contains complete application examples demonstrating Reflex framework patterns.

## Examples

### counter-app.md
A simple counter application demonstrating:
- Base state variables
- Event handlers
- Computed vars
- Conditional rendering
- Layout components

### dashboard-app.md
A comprehensive dashboard application demonstrating:
- Multiple computed vars (sales totals, profit margin)
- Background events for async data refresh
- Recharts integration (area chart)
- Data table with search, sort, pagination
- Reusable components
- Grid layouts
- Responsive design

### form-validation.md
Real-time form validation demonstrating:
- Computed vars for validation rules
- Visual feedback and error messages
- Password confirmation matching
- Disabled submit until valid
- Success state handling

### real-time-collaboration.md
Multiplayer collaborative counter demonstrating:
- SharedState for cross-client sync
- Connection management
- Real-time updates
- Presence awareness
- Redis configuration

### chart-dashboard.md
Data visualization dashboard demonstrating:
- Multiple chart types (area, bar, pie)
- Plotly integration
- KPI cards with computed metrics
- Responsive grid layouts
- Interactive filters

## Running Examples

Each example includes setup instructions:

```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install Reflex
pip install reflex

# For Plotly charts (chart-dashboard.md)
pip install plotly

# For real-time collaboration (real-time-collaboration.md)
# Install and start Redis locally
brew install redis  # macOS
sudo apt install redis-server  # Ubuntu
redis-server

# Run the app
reflex run
```

Open http://localhost:3000 to view the application.

## Example Categories

### Beginner
- **counter-app.md**: Start here for basic state and events

### Intermediate
- **form-validation.md**: Computed vars and real-time validation
- **dashboard-app.md**: Charts, tables, and background events

### Advanced
- **real-time-collaboration.md**: SharedState and real-time features
- **chart-dashboard.md**: Multiple chart libraries and complex layouts
