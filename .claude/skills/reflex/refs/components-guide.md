# Reflex Components Reference

Complete list of built-in UI components in Reflex.

## Layout Components

| Component | Description | Props |
|-----------|-------------|-------|
| `rx.vstack` | Vertical stack layout | `spacing`, `align`, `justify` |
| `rx.hstack` | Horizontal stack layout | `spacing`, `align`, `justify` |
| `rx.box` | Custom styled container | `padding`, `margin`, `background` |
| `rx.center` | Centered content | `width`, `height` |
| `rx.flex` | Flexbox layouts | `direction`, `wrap`, `justify` |
| `rx.grid` | Grid system | `columns`, `rows`, `spacing` |
| `rx.container` | Max-width container | `size`, `max_width` |
| `rx.card` | Card component | `size`, `variant` |
| `rx.fragment` | Multiple children without wrapper | none |
| `rx.spacer` | Flexible spacing | none |
| `rx.separator` | Visual divider | `orientation`, `variant` |

## Display Components

| Component | Description | Props |
|-----------|-------------|-------|
| `rx.avatar` | User avatar | `src`, `fallback`, `size` |
| `rx.badge` | Status badge | `color_scheme`, `variant` |
| `rx.callout` | Information callout | `icon`, `variant` |
| `rx.code` | Code block | `language`, `theme` |
| `rx.icon` | Icon (Lucide) | `tag`, `size` |
| `rx.progress` | Progress bar | `value`, `max` |
| `rx.spinner` | Loading spinner | `size`, `color` |
| `rx.text` | Text component | `size`, `weight`, `color` |
| `rx.heading` | Heading (h1-h6) | `size`, `as_` |
| `rx.image` | Image | `src`, `alt`, `width` |

## Form Components

| Component | Description | Props |
|-----------|-------------|-------|
| `rx.input` | Text input | `type`, `placeholder`, `size` |
| `rx.textarea` | Multi-line text | `rows`, `placeholder` |
| `rx.checkbox` | Checkbox | `default_checked` |
| `rx.switch` | Toggle switch | `default_checked` |
| `rx.radio` | Radio group | `items`, `direction` |
| `rx.select` | Dropdown select | `items`, `placeholder` |
| `rx.slider` | Range slider | `min`, `max`, `default_value` |

## Button Components

| Component | Description | Props |
|-----------|-------------|-------|
| `rx.button` | Button | `variant`, `size`, `color_scheme` |
| `rx.button_group` | Button group | `attached` |

## Navigation Components

| Component | Description | Props |
|-----------|-------------|-------|
| `rx.tabs.root` | Tabs container | `variant` |
| `rx.tabs.list` | Tab buttons | none |
| `rx.tabs.trigger` | Tab button | `value` |
| `rx.tabs.content` | Tab content | `value` |
| `rx.accordion.root` | Accordion container | `collapsible` |
| `rx.accordion.item` | Accordion item | `value` |
| `rx.accordion.trigger` | Accordion trigger | none |
| `rx.accordion.content` | Accordion content | none |
| `rx.link` | Link | `href`, `underline` |

## Data Display

| Component | Description | Props |
|-----------|-------------|-------|
| `rx.data_table` | Data table | `data`, `columns`, `search`, `sort` |
| `rx.foreach` | Dynamic list rendering | `each`, `render_fn` |
| `rx.list` | List container | none |
| `rx.list.item` | List item | none |

## Utility Components

| Component | Description | Props |
|-----------|-------------|-------|
| `rx.cond` | Conditional rendering | `cond`, `comp1`, `comp2` |
| `rx.match` | Pattern matching | `value`, `cases` |
| `rx.fragment` | Wrapperless container | none |

## Chart Components (Recharts)

| Component | Description |
|-----------|-------------|
| `rx.recharts.area_chart` | Area chart |
| `rx.recharts.bar_chart` | Bar chart |
| `rx.recharts.line_chart` | Line chart |
| `rx.recharts.pie_chart` | Pie chart |
| `rx.recharts.radar_chart` | Radar chart |
| `rx.recharts.scatter_chart` | Scatter chart |
| `rx.recharts.composed_chart` | Mixed chart types |
| `rx.recharts.area` | Area series |
| `rx.recharts.bar` | Bar series |
| `rx.recharts.line` | Line series |
| `rx.recharts.pie` | Pie series |
| `rx.recharts.x_axis` | X axis |
| `rx.recharts.y_axis` | Y axis |
| `rx.recharts.graphing_tooltip` | Tooltip |

## File Upload

| Component | Description | Props |
|-----------|-------------|-------|
| `rx.upload` | File upload area | `accept`, `max_files` |

## External Charts

| Component | Description | Package |
|-----------|-------------|---------|
| `rx.plotly` | Plotly charts | Built-in |
| `rx.pyplot` | Matplotlib charts | `reflex-pyplot` |
