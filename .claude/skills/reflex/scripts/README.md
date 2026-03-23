# Reflex Scripts

Utility scripts for Reflex development.

## Scripts

### create_reflex_app.py
Create a new Reflex application with recommended project structure.

**Usage:**
```bash
python create_reflex_app.py <app_name>
```

**Creates:**
- `app_name/` directory
- `rxconfig.py` configuration file
- `app_name.py` main application file
- `requirements.txt` dependencies
- `.gitignore` for Reflex projects
- `README.md` with setup instructions
- `assets/` directory for static files
- `components/` directory for reusable components

### reflex_component_template.py
Template for creating reusable Reflex components with ComponentState.

**Features:**
- Isolated state per component instance
- Event handlers
- Computed vars
- Reusable component factory pattern

**Usage:**
Copy the template and customize for your component:
1. Rename `MyComponent` class
2. Add state variables
3. Implement event handlers
4. Create component factory: `my_component = MyComponent.create`

## Running Scripts

Make scripts executable (Linux/macOS):
```bash
chmod +x create_reflex_app.py
./create_reflex_app.py my_app
```

Or run with Python:
```bash
python create_reflex_app.py my_app
```
