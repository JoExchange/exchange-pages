# The Exchange V2 in GHL: paste steps

"The Exchange V2" is a **copy of the current "The Exchange" website** in GHL, so it already has every page at the right address, plus the hanger rental checkouts (/rentals, /rentals-2week, /rentals-4week), the store pages and the forms. The live site keeps running untouched until launch day.

The files in this folder are made by `site/build_ghl.py` from the approved preview. Don't edit them by hand. Ask Wren for changes and re-paste the page that changed.

## Once only

1. **Photos.** In Media Storage, make a folder called "Website V2" and drag in every file from the `images` folder (22 files). Tell Wren when they're in. Wren reads their GHL addresses and rebuilds the pack, so the photos appear. Until then, pictures show as `REPLACE-IMAGE-...`.
2. **Site-wide code.** Open The Exchange V2 > Settings.
   - **Head tracking code:** the Google Analytics, Tag Manager and Meta pixel code is already there (copied from the old site). Leave it. Underneath it, paste all of `01-site-head.html` (fonts and the new design).
   - **Body tracking code:** keep the Google Tag Manager lines at the top. **Delete the big `<script type="application/ld+json">` block** below them. Each new page brings its own, more accurate version, and two versions confuse Google.

## For each of the 26 pages (list in `page-settings.md`)

1. Open the page in the builder. Delete all its old sections (and any old header and footer on it).
2. Add one **full-width section** with one row and one column. Set the padding to 0 on each.
3. Add a **Custom JS/HTML (Code)** element and paste the whole of `paste/<file>.html`. Save.
4. Page **Settings > SEO meta data:** title, description and social image from `page-settings.md`.
5. Page **Settings > Head tracking code:** paste `head/<file>.html` (canonical link, noindex where needed, and the page's schema).
6. Click **Save**, then check the page on the preview link on desktop and phone.

Pages from the old site that aren't in the list (old archive pages, /freetrial and so on) stay as they are for now. On launch day they become redirects (see `redirects.md`).

## Things to know

- **Forms and bookings** are the same GHL forms and calendars as now, embedded in the code. They work as soon as the page is on GHL.
- **Thrift Trail map** only shows on the real domain (the Google Maps key is locked to it). On the preview link the shop list shows, but the map doesn't until launch.
- The pages keep their current addresses, so Google and AI rankings carry over.

## Launch day (only with Jo's go)

1. Settings > Domains: move www.theexchangenoosa.com.au from "The Exchange" to "The Exchange V2".
2. Add the 301 redirects in `redirects.md`.
3. Check every page on the live domain, a booking, a form and the rentals checkout.
4. Submit the sitemap in Google Search Console.
