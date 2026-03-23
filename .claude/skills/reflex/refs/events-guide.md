# Reflex Events Reference

Complete guide to event handling in Reflex.

## Event Types

### Special Events

| Event | Description | Usage |
|-------|-------------|-------|
| `on_click` | Button/element clicked | `rx.button("Click", on_click=State.handler)` |
| `on_change` | Input value changed | `rx.input(on_change=State.set_text)` |
| `on_blur` | Input lost focus | `rx.input(on_blur=State.validate)` |
| `on_focus` | Input gained focus | `rx.input(on_focus=State.show_hint)` |
| `on_mount` | Component mounted | `rx.box(on_mount=State.initialize)` |
| `on_unmount` | Component unmounted | `rx.box(on_unmount=State.cleanup)` |

## Event Actions

| Action | Description | Example |
|--------|-------------|---------|
| `rx.redirect(path)` | Navigate to route | `rx.redirect("/dashboard")` |
| `rx.redirect(url, is_external=True)` | Open external URL | `rx.redirect("https://example.com", is_external=True)` |
| `rx.back()` | Go back in history | `rx.back()` |
| `rx.window_alert(message)` | Show browser alert | `rx.window_alert("Hello!")` |
| `rx.console_log(message)` | Log to console | `rx.console_log("Debug")` |
| `rx.download(url)` | Download file | `rx.download("/file.pdf")` |
| `rx.download(data, filename)` | Download data | `rx.download("text", "file.txt")` |
| `rx.set_clipboard(text)` | Copy to clipboard | `rx.set_clipboard("text")` |
| `rx.set_focus(id)` | Focus element | `rx.set_focus("input-id")` |
| `rx.scroll_to(id)` | Scroll to element | `rx.scroll_to("section-id")` |

## Event Handler Types

| Feature | Global State (rx.State) | ComponentState |
|---------|------------------------|----------------|
| Scope | App-wide | Per component instance |
| Isolation | Shared across app | Isolated per instance |
| Use Case | Main app logic | Reusable components |
| Event Conflicts | Possible | No conflicts |

## Background Event Rules

| Rule | Description |
|------|-------------|
| Must be `async` | Background event handlers must be async functions |
| Use `@rx.event(background=True)` | Decorator enables background execution |
| Use `yield` for updates | Yield to send intermediate state updates |
| Non-blocking | UI remains responsive during execution |
