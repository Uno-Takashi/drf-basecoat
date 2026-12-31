# Options

All options are in one setting. Every option can be left out.

```python
DRF_BASECOAT = {
    "SITE_NAME": "Bookshop",
    "LOGO": "bookshop/logo.svg",
    "HOME_URL": "/",
    "COLOR_SCHEME": "auto",
    "STYLESHEETS": ["bookshop/api.css"],
}
```

| Option | Default | |
|---|---|---|
| `SITE_NAME` | none | The name in the bar and on the sign-in page. Without it they say "Django REST framework" |
| `LOGO` | none | A picture in place of the name: its name among the static files, or an address. The name becomes its text for screen readers |
| `HOME_URL` | `"/"` | Where your name and logo lead to |
| `COLOR_SCHEME` | `"auto"` | `"light"` or `"dark"` for one look. `"auto"` follows the system of the visitor |
| `STYLESHEETS` | none | A list of your own stylesheets, loaded after that of the theme |
| `STYLE` | `"vega"` | One of the eight styles of Basecoat, see below |

`manage.py check` finds unknown options and wrong values.

## Colours

Basecoat takes its colours from the variables of [shadcn/ui](https://ui.shadcn.com/docs/theming). Set them in a
stylesheet of your own:

```css
/* bookshop/static/bookshop/api.css */
:root {
    --primary: light-dark(oklch(0.511 0.096 186.391), oklch(0.777 0.152 181.912));
    --primary-foreground: light-dark(#fff, #000);
    --radius: 0.375rem;
}
```

`light-dark()` has the value for light first. It works with every `COLOR_SCHEME`.

## Styles

The styles of Basecoat differ in sizes, corners, shadows and spaces: `vega`, `nova`, `maia`, `lyra`, `mira`, `luma`,
`sera` and `rhea`.

![A page in the eight styles](images/styles.png)
