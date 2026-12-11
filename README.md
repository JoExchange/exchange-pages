# exchange-pages

Page content for theexchangenoosa.com.au that Claude can update without anyone opening the GHL builder.

## How it works
Each GHL page has one Custom HTML/JS element containing:

```html
<div data-xp-page="PAGE-NAME"></div>
<script src="https://joexchange.github.io/exchange-pages/loader.js" defer></script>
```

The loader pulls `pages/PAGE-NAME.html` from this repo and shows it inside the GHL page, between the site's own header and footer. Edit the file here, and the live page changes within a few minutes (GitHub Pages rebuild plus a one-minute cache).

| GHL page | URL | Page name |
|---|---|---|
| Privacy Policy | /creative-exchange/privacy | `privacy` |
| The Work Exchange Terms | /work-exchange-terms | `work-exchange-terms` |
| Hanger Rental Terms | /fashion-exchange-terms | `fashion-exchange-terms` |

## Files
- `loader.js`: the script GHL loads. Don't rename it.
- `styles.css`: shared styles, all scoped under `.xp`.
- `pages/`: one file per page. Body content only, no `<html>` or `<head>`.
- `preview/`: standalone previews for checking changes before they go live.

## Rules
- Nothing goes live without Jo's OK.
- Legal wording (privacy, terms) is copied exactly. Only layout changes without Jo's sign-off.
- SEO pages (offices, pricelist, home) stay in the GHL builder until we move the whole site, because search engines read loaded-in content poorly.
