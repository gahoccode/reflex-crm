# Reflex Plugins

Reflex plugins extend the framework's functionality during the compilation process. Plugins can modify how your app is built, add new features, or generate additional files.

## Overview

Plugins are configured in `rxconfig.py` and run during the app compilation phase. They can:

- Generate additional files (e.g., sitemaps, RSS feeds)
- Process and transform code
- Add styling frameworks (e.g., Tailwind CSS)
- Customize the compilation process

## Built-in Plugins

### SitemapPlugin

Automatically generates a `sitemap.xml` file for your app, listing all routes for SEO purposes.

```python
import reflex as rx
from reflex.plugins.sitemap import SitemapPlugin

config = rx.Config(
    app_name="my_app",
    plugins=[
        SitemapPlugin(
            base_url="https://myapp.com",  # Required: Your app's base URL
            exclude_routes=["/admin"],     # Optional: Routes to exclude
            changefreq="daily",             # Optional: Change frequency
            priority=None,                  # Optional: Priority (0.0-1.0)
        ),
    ],
)
```

**SitemapPlugin Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `base_url` | str | *required* | Your app's base URL (e.g., `https://example.com`) |
| `exclude_routes` | List[str] | `[]` | Routes to exclude from sitemap |
| `changefreq` | str | `"daily"` | How often content changes (`always`, `hourly`, `daily`, `weekly`, `monthly`, `yearly`, `never`) |
| `priority` | float | `None` | Priority relative to other pages (0.0-1.0) |

### TailwindV4Plugin

Enables Tailwind CSS v4 for styling your app.

```python
import reflex as rx
from reflex.plugins.tailwind import TailwindV4Plugin

config = rx.Config(
    app_name="my_app",
    plugins=[
        TailwindV4Plugin(),
    ],
)
```

**TailwindV4Plugin Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `tailwind_config` | dict | `{}` | Custom Tailwind configuration |

### TailwindV3Plugin

Enables Tailwind CSS v3 for styling your app.

```python
import reflex as rx
from reflex.plugins.tailwind import TailwindV3Plugin

config = rx.Config(
    app_name="my_app",
    plugins=[
        TailwindV3Plugin(),
    ],
)
```

**TailwindV3Plugin Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `tailwind_config` | dict | `{}` | Custom Tailwind configuration |

## Plugin Configuration in rxconfig.py

Plugins are added to the `plugins` list in your `rxconfig.py`:

```python
import reflex as rx
from reflex.plugins.sitemap import SitemapPlugin
from reflex.plugins.tailwind import TailwindV4Plugin

config = rx.Config(
    app_name="my_app",
    # Other config options...
    frontend_port=3000,
    backend_port=8000,
    # Add plugins
    plugins=[
        SitemapPlugin(
            base_url="https://myapp.com",
            exclude_routes=["/admin", "/api"],
        ),
        TailwindV4Plugin(
            tailwind_config={
                "theme": {
                    "extend": {
                        "colors": {
                            "primary": "#3b82f6",
                        },
                    },
                },
            },
        ),
    ],
)
```

## Default Plugins

Reflex includes some plugins by default. Default plugins are automatically loaded unless explicitly disabled:

```python
config = rx.Config(
    app_name="my_app",
    plugins=[
        # Custom plugins are added to defaults
        SitemapPlugin(base_url="https://myapp.com"),
    ],
    # To disable all default plugins:
    # disable_default_plugins=True,
)
```

## Plugin Order

Plugins execute in the order they appear in the `plugins` list. This can matter when plugins depend on each other:

```python
config = rx.Config(
    app_name="my_app",
    plugins=[
        PluginA(),  # Runs first
        PluginB(),  # Runs second
        PluginC(),  # Runs third
    ],
)
```

## Creating Custom Plugins

Create custom plugins by inheriting from the base `Plugin` class:

```python
import reflex as rx
from reflex.plugins import Plugin

class CustomPlugin(Plugin):
    """A custom plugin that generates a custom file."""

    def __init__(self, custom_option: str = "default"):
        super().__init__()
        self.custom_option = custom_option

    def process(self, app: rx.App) -> None:
        """Called during compilation. Override this method."""
        # Your custom logic here
        output_path = app.output_dir / "custom-file.txt"
        output_path.write_text(f"Custom option: {self.custom_option}")

# Use your custom plugin
config = rx.Config(
    app_name="my_app",
    plugins=[
        CustomPlugin(custom_option="my-value"),
    ],
)
```

### Plugin Base Methods

```python
from reflex.plugins import Plugin

class MyPlugin(Plugin):
    def __init__(self, **kwargs):
        """Initialize plugin with configuration."""
        super().__init__(**kwargs)
        self.my_config = kwargs.get("my_config", "default")

    def process(self, app: rx.App) -> None:
        """
        Main plugin method called during compilation.

        Args:
            app: The Reflex app instance being compiled
        """
        # Access app properties
        output_dir = app.output_dir
        pages = app.pages

        # Your plugin logic here
        pass

    def pre_process(self, app: rx.App) -> None:
        """Called before main processing. Optional."""
        pass

    def post_process(self, app: rx.App) -> None:
        """Called after main processing. Optional."""
        pass
```

## Common Plugin Patterns

### Pattern 1: Static File Generation

```python
class RobotsTxtPlugin(Plugin):
    """Generate robots.txt file."""

    def __init__(self, disallow_paths: List[str] = None):
        super().__init__()
        self.disallow_paths = disallow_paths or ["/admin"]

    def process(self, app: rx.App) -> None:
        content = "User-agent: *\n"
        for path in self.disallow_paths:
            content += f"Disallow: {path}\n"

        output_path = app.output_dir / "robots.txt"
        output_path.write_text(content)
```

### Pattern 2: Asset Processing

```python
class ImageOptimizationPlugin(Plugin):
    """Optimize images during compilation."""

    def __init__(self, quality: int = 85):
        super().__init__()
        self.quality = quality

    def process(self, app: rx.App) -> None:
        from PIL import Image

        assets_dir = app.output_dir / "assets"
        for img_path in assets_dir.glob("**/*.png"):
            img = Image.open(img_path)
            img.save(img_path, optimize=True, quality=self.quality)
```

### Pattern 3: Code Transformation

```python
class AnalyticsPlugin(Plugin):
    """Inject analytics tracking into compiled pages."""

    def __init__(self, tracking_id: str):
        super().__init__()
        self.tracking_id = tracking_id

    def post_process(self, app: rx.App) -> None:
        """Inject tracking script into compiled HTML."""
        js_file = app.output_dir / "_static" / "main.js"
        content = js_file.read_text()

        tracking_script = f"""
        // Analytics tracking
        window.dataLayer = window.dataLayer || [];
        function gtag(){{dataLayer.push(arguments);}}
        gtag('js', new Date());
        gtag('config', '{self.tracking_id}');
        """

        js_file.write_text(content + tracking_script)
```

## Plugin Management

### Listing Active Plugins

```python
import reflex as rx

config = rx.Config(
    app_name="my_app",
    plugins=[
        SitemapPlugin(base_url="https://myapp.com"),
        TailwindV4Plugin(),
    ],
)

# Access plugins during development
for plugin in config.plugins:
    print(f"Active plugin: {plugin.__class__.__name__}")
```

### Conditional Plugins

```python
import os

config = rx.Config(
    app_name="my_app",
    plugins=[
        SitemapPlugin(base_url="https://myapp.com"),
        # Only add analytics in production
        *(lambda: (AnalyticsPlugin(tracking_id="GA-XXXXX"),) if os.getenv("ENV") == "production" else ())(),
    ],
)
```

## Available Plugin Imports

```python
# Core plugin base
from reflex.plugins import Plugin

# Built-in plugins
from reflex.plugins.sitemap import SitemapPlugin
from reflex.plugins.tailwind import TailwindV4Plugin
from reflex.plugins.tailwind import TailwindV3Plugin

# Additional plugins may be available via
# pip install reflex-[plugin-name]
```

## Best Practices

1. **Plugin order matters** - Put dependent plugins after their dependencies
2. **Keep plugins focused** - Each plugin should do one thing well
3. **Use descriptive names** - Plugin names should clearly indicate their purpose
4. **Handle errors gracefully** - Plugins should fail with clear error messages
5. **Test plugins** - Verify plugin output after compilation
6. **Document custom plugins** - Include docstrings and usage examples

## Troubleshooting

### Plugin Not Running

```python
# Ensure plugin is in the plugins list
config = rx.Config(
    app_name="my_app",
    plugins=[
        MyPlugin(),  # Must be instantiated here
    ],
)
```

### Plugin Output Not Found

Check the output directory after compilation:

```bash
ls -la .web/public/  # For static files
ls -la .web/_static/  # For compiled assets
```

### Conflicting Plugins

If plugins conflict, adjust the order or disable one:

```python
config = rx.Config(
    app_name="my_app",
    plugins=[
        TailwindV3Plugin(),  # Use v3 instead of v4
        # TailwindV4Plugin(),  # Commented out to avoid conflict
    ],
)
```

## See Also

- [Reflex Configuration](../SKILL.md#configuration-file-rxconfigpy) - Main config file setup
- [Reflex CLI Commands](../SKILL.md#cli-commands) - Building and compiling apps
- [Custom Components](components-guide.md) - Creating reusable UI components
