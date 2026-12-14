# The Exchange V2 in GHL: paste steps

"The Exchange V2" is a **copy of the current "The Exchange" website** in GHL, so it already has every page at the right address, plus the hanger rental checkouts (/rentals, /rentals-2week, /rentals-4week), the store pages and the forms. The live site keeps running untouched until launch day.

The files in this folder are made by `site/build_ghl.py` from the approved preview. Don't edit them by hand. Ask Wren for changes and re-paste the page that changed.

## Once only

1. **Photos.** In Media Storage, make a folder called "Website V2" and drag in every file from the `images` folder (22 files). Tell Wren when they're in. Wren reads their GHL addresses and rebuilds the pack, so the photos appear. Until then, pictures show as `REPLACE-IMAGE-...`.
2. **Site-wide code.** Open The Exchange V2 > Settings. (The copy came across with these boxes empty.)
   - **Head tracking code:** paste all of `00-tracking-head.html` (Google Analytics, Tag Manager, Meta pixel), then all of `01-site-head.html` underneath (fonts and the new design).
   - **Body tracking code:** paste only these Tag Manager lines:
     `<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-TX3QXKF6" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>`
     Don't copy the old site's big schema block: each new page brings its own, more accurate version.
   - **Auto generate schema:** switch it OFF if you see it. GHL's automatic schema would clash with the hand-written one.

## For each of the other 25 pages (list in `page-settings.md`)

1. Open the page in the builder (the home page is the one called "Home", address /home-legacy, which shows at the main address). Delete all its old sections (and any old header and footer on it).
2. Add one **full-width section** with one row and one column. Set the padding to 0 on each.
3. Add a **Custom JS/HTML (Code)** element and paste the whole of `paste/<file>.html`. Save.
4. Page **Settings > SEO meta data:** title, description and social image from `page-settings.md`.
5. Page **Settings > Head tracking code:** paste `head/<file>.html` (canonical link, noindex where needed, and the page's schema).
6. Click **Save**, then check the page on the preview link on desktop and phone.

Pages from the old site that aren't in the list (old archive pages, /freetrial and so on) stay as they are for now. On launch day they become redirects (see `redirects.md`).

## The virtual office page is different

`/join/virtual-office` isn't part of the website. It's the order form page in the funnel **"WE - Virtual Office"**, and the payment form there must stay.
1. In that funnel: Settings > Head tracking code: paste `00-tracking-head.html` and `01-site-head.html`, the same as the website.
2. On its Order Form page, keep the GHL order form. Remove the other old sections.
3. **Above** the order form, add a full-width section with a Code element and paste `paste/join--virtual-office.html`.
4. **Below** the order form, add another one and paste `paste/join--virtual-office--below-order-form.html` (footer).
5. Page settings: SEO and `head/join--virtual-office.html`, the same as other pages. The "Secure Your Address" button jumps down to the order form.

## Things to know

- **Forms and bookings** are the same GHL forms and calendars as now, embedded in the code. They work as soon as the page is on GHL.
- **Thrift Trail map** only shows on the real domain (the Google Maps key is locked to it). On the preview link the shop list shows, but the map doesn't until launch.
- The pages keep their current addresses, so Google and AI rankings carry over.

## Launch day (only with Jo's go)

1. Settings > Domains: move www.theexchangenoosa.com.au from "The Exchange" to "The Exchange V2".
2. Add the 301 redirects in `redirects.md`, except `/home-legacy`: in this site the Home page itself uses that address and shows at the main address, so leave it.
3. Check every page on the live domain, a booking, a form and the rentals checkout.
4. Submit the sitemap in Google Search Console.
