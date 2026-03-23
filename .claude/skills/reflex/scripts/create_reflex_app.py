#!/usr/bin/env python3
"""
Create a new Reflex application with recommended project structure.

Usage:
    python create_reflex_app.py <app_name>
"""

import os
import sys
from pathlib import Path

def create_app(app_name: str):
    """Create a new Reflex app with proper structure."""
    base_path = Path.cwd() / app_name

    if base_path.exists():
        print(f"Error: Directory '{app_name}' already exists")
        sys.exit(1)

    # Create directories
    (base_path / "assets").mkdir(parents=True)
    (base_path / "components").mkdir(parents=True)

    # Create rxconfig.py
    config_content = f'''import reflex as rx

config = rx.Config(
    app_name="{app_name}",
    frontend_port=3000,
    backend_port=8000,
)
'''
    (base_path / "rxconfig.py").write_text(config_content)

    # Create main app file
    app_content = '''"""Main application entry point."""

import reflex as rx


class State(rx.State):
    """Base application state."""

    count: int = 0

    def increment(self):
        """Increment the counter."""
        self.count += 1


@rx.page(route="/", title="Home")
def index():
    """Home page."""
    return rx.center(
        rx.vstack(
            rx.heading("Welcome to Reflex!", size="9"),
            rx.text(f"Count: {State.count}", size="6"),
            rx.button("Increment", on_click=State.increment, size="3"),
            spacing="4",
        ),
        min_height="100vh",
    )


app = rx.App()
app.add_page(index)
'''
    (base_path / f"{app_name}.py").write_text(app_content)

    # Create .gitignore
    gitignore_content = """# Reflex
.reflex/
frontend/
__pycache__/
*.pyc
*.pyo
*.pyd
.Python

# Environment
.env
.venv
venv/
ENV/

# Database
*.db
*.sqlite

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
"""
    (base_path / ".gitignore").write_text(gitignore_content)

    # Create requirements.txt
    requirements_content = """reflex
"""
    (base_path / "requirements.txt").write_text(requirements_content)

    # Create README
    readme_content = f"""# {app_name.title()}

A Reflex web application.

## Setup

```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt

# Initialize Reflex
reflex init

# Run development server
reflex run
```

## Development

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000

## Project Structure

```
{app_name}/
├── {app_name}.py      # Main app file
├── rxconfig.py        # Reflex configuration
├── requirements.txt   # Python dependencies
├── assets/           # Static assets (images, fonts)
└── components/       # Reusable components
```

## Learn More

- [Reflex Docs](https://reflex.dev/docs)
- [Components](https://reflex.dev/docs/library)
"""
    (base_path / "README.md").write_text(readme_content)

    print(f"Created Reflex app: {app_name}")
    print(f"\nNext steps:")
    print(f"  cd {app_name}")
    print(f"  python3 -m venv .venv")
    print(f"  source .venv/bin/activate")
    print(f"  pip install -r requirements.txt")
    print(f"  reflex init")
    print(f"  reflex run")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python create_reflex_app.py <app_name>")
        sys.exit(1)

    create_app(sys.argv[1])
