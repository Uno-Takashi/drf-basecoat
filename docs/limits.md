# Limits

- **The HTML is that of REST framework.** That includes what it lacks: labels are not connected with their fields, and
  some icons have no text for screen readers. A stylesheet cannot change that.
- **Errors at choices.** REST framework up to 3.18 does not mark a list of radio buttons or checkboxes with an error,
  so the text below it is grey. In other fields it does not tell errors from help texts, and both are red.
- **Errors on admin pages.** The box that shows them can stay closed in Chrome and Safari, with and without the theme:
  the script of REST framework may start too late for it. The browsable API shows the same errors below its fields.
- **No switch between light and dark on the page.** `COLOR_SCHEME` sets one look for all visitors.
- **The pages of `include_docs_urls` and Swagger UI** have stylesheets of their own and stay as they are.
- **`BrowsableAPIRenderer.code_style`** (Pygments) has the colours that you choose there, in light and dark.
- **Content Security Policy.** REST framework itself has inline scripts and styles. The theme adds none.
- **The fonts of the styles** are not included. Basecoat leaves them to the project, so pages have the font of the
  system. Set `--font-sans` and `@font-face` in your own stylesheet.

Some colours differ from Basecoat, because text needs a contrast of 4.5 to be read easily:

- Red in light mode is one step darker, for the *Delete* button and for errors.
- Red words on a button are a little darker while the mouse is on it, and lighter in dark mode.
- Hints in empty fields are a little darker, and lighter in dark mode.

Tested are the engines of Chrome, Firefox and Safari in their current versions on Linux. The stylesheets use
`light-dark()`, `oklch()`, `color-mix()` and `:has()`, which browsers have since May 2024.
