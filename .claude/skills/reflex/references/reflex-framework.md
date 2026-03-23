# Reflex Framework Comprehensive Reference

Complete reference for the Reflex Python web framework.

## Table of Contents

1. [Framework Overview](#framework-overview)
2. [Installation](#installation)
3. [Configuration](#configuration)
4. [CLI Commands](#cli-commands)
5. [Deployment](#deployment)

---

## Framework Overview

### What is Reflex?

Reflex is an open-source Python framework for building and deploying web applications without requiring JavaScript or web development experience. It compiles your Python code to a React frontend, handling:

- **State synchronization** between frontend and backend
- **Event handling** and routing
- **Hot reloading** during development
- **Production deployment** with single command

### Key Features

- **Pure Python**: Write both frontend and backend in Python
- **Reactive State**: UI updates automatically when state changes
- **60+ Components**: Built-in UI components based on Radix UI
- **Charts**: Built-in Recharts, Plotly, and Matplotlib support
- **Real-time**: WebSocket support for live updates
- **Deployment**: One-command deployment to hosting

### When to Use Reflex

- Building web apps without JavaScript experience
- Creating dashboards and admin panels
- Developing data-driven applications with charts
- Building internal tools and prototypes
- Migrating from Streamlit to more powerful framework
- Creating real-time collaborative applications
- Deploying Python web apps with minimal configuration

---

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

#### Using venv

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install reflex
reflex init
```

#### Using conda

```bash
conda create -n reflex-env python=3.10
conda activate reflex-env
pip install reflex
reflex init
```

#### Using poetry

```bash
poetry init
poetry add reflex
reflex init
```

### Apple Silicon Setup

For Mac M1/M2/M3, install Rosetta 2:

```bash
softwareupdate --install-rosetta
```

---

## Configuration

Reflex apps can be configured using three methods, in order of precedence:

1. **Configuration file** (`rxconfig.py`)
2. **Environment variables**
3. **Command line arguments** (overrides all others)

### Configuration File (rxconfig.py)

Running `reflex init` creates an `rxconfig.py` file in your project root directory.

```python
import reflex as rx

config = rx.Config(
    app_name="my_app",
    frontend_port=3000,
    backend_port=8000,
)
```

#### Common Config Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `app_name` | str | Required | Name of your application |
| `frontend_port` | int | 3000 | Port for frontend development server |
| `backend_port` | int | 8000 | Port for backend API server |
| `backend_host` | str | 127.0.0.1 | Host for backend server |
| `database_url` | str | None | Database connection string |
| `redis_url` | str | None | Redis connection string for PubSub |

### Environment Variables

Override the configuration file by setting environment variables. Environment variables are named after the config parameter in uppercase.

```bash
# Override the frontend port
export FRONTEND_PORT=3001

# Override the backend port
export BACKEND_PORT=8001

# Override the app name
export APP_NAME="my_app"

# Set database URL
export DATABASE_URL="postgresql://user:pass@localhost/db"

# Set Redis URL
export REDIS_URL="redis://localhost:6379"
```

### Command Line Arguments

Override both the configuration file and environment variables by passing command line arguments to `reflex run`.

```bash
# Override port settings
reflex run --frontend-port 3001 --backend-port 8001

# Run in production mode
reflex run --frontend-only

# Enable log level
reflex run --loglevel debug

# Specify host
reflex run --backend-host 0.0.0.0
```

### Customizable App Data Directory

The `REFLEX_DIR` environment variable changes where Reflex writes helper tools like Bun and NodeJS.

```bash
# Set custom Reflex directory
export REFLEX_DIR="/path/to/custom/reflex"
```

**Default directories by platform:**

| Platform | Default Path |
|----------|-------------|
| Windows | `C:/Users/<username>/AppData/Local/reflex` |
| macOS | `~/Library/Application Support/reflex` |
| Linux | `~/.local/share/reflex` |

---

## CLI Commands

### Basic Commands

```bash
# Initialize a new Reflex app
reflex init

# Run the development server (http://localhost:3000)
reflex run

# Alternative execution without virtual environment
python3 -m reflex init
python3 -m reflex run
```

### Hosting & Deployment

```bash
# Deploy to Reflex hosting service
reflex deploy

# Export the app to a zip file
reflex export

# Authentication
reflex login
reflex logout

# Cloud management
reflex cloud
```

### Database & Components

```bash
# Database schema management
reflex db

# Create custom components
reflex component

# Rename the app
reflex rename

# Run helper scripts
reflex script
```

### Development

```bash
# Local build execution for contributions
uv run reflex init
uv run reflex run

# Show version
reflex --version

# Show help
reflex --help
```

---

## Deployment

### Reflex Hosting

```bash
# Login to Reflex hosting
reflex login

# Deploy your app
reflex deploy

# Deploy with custom environment variables
reflex deploy --env-file .env.production
```

### Static Export

```bash
# Export app as static files
reflex export

# Export with specific output directory
reflex export --output-dir ./dist
```

### Environment Variables for Production

Create a `.env.production` file:

```bash
# Database
DATABASE_URL=postgresql://user:pass@host/db

# Redis
REDIS_URL=redis://host:6379

# API Keys
API_KEY=your_production_api_key
```

---

## Hot Reloading

Reflex automatically hot reloads your code changes. Simply save your files and the browser will refresh automatically with your updates.

### Hot Reload Behavior

- **State preservation**: State is preserved during hot reload when possible
- **Component updates**: UI components update immediately
- **State changes**: New state variables are added automatically
- **Limitations**: Some changes may require manual refresh

---

## App Structure

### Basic App Structure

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

### Project Structure

```
my-reflex-app/
├── .web/
│   └── (generated frontend files)
├── assets/
│   └── (static files)
├── rxconfig.py
└── my_app/
    ├── __init__.py
    ├── state.py
    ├── pages.py
    └── components.py
```

---

## Resources

- [Official Documentation](https://reflex.dev/docs)
- [GitHub](https://github.com/reflex-dev/reflex)
- [Component Library](https://reflex.dev/docs/library)
- [API Reference](https://reflex.dev/docs/api-reference)
