# The Exchange Noosa website: instructions for Claude

This repo holds the website for The Exchange Noosa (theexchangenoosa.com.au), owned by Jo Yates. Read this whole file before designing, writing or changing any page. These are Jo's standing rules. Where a page already follows them, match it. Where it doesn't, fix it.

The reference build is `preview/home/index.html`. When in doubt, copy how that page does it.

## The business

One building at 29 Rene St, Noosaville QLD 4566, with three businesses (the "exchanges"):

| Exchange | What it is | Level | Colour |
| --- | --- | --- | --- |
| The Work Exchange | Coworking: hot desks, dedicated desks, private offices, boardroom, virtual office | Street Level | Blue |
| The Creative Exchange | Photography studio, podcast studio, portrait sessions, workshops | Lower Level | Green |
| The Fashion Exchange | Curated pre-loved fashion store, open to the public; people can sell through it | Lower Level | Pink |

Call the floors **Street Level** and **Lower Level**, never upstairs or downstairs.

Contact: hello@theexchangenoosa.com.au · 07 5448 1935 · Google Business Profile https://maps.app.goo.gl/ZrCDMDpSQFQ7XWkR8

## Typography

- **Headlines:** Playfair Display (Google Fonts).
- **Everything else:** DM Sans (Google Fonts). Body text, buttons, labels, navigation, captions.
- No other fonts. Never fake-condense a font with `scaleX` or similar.
- **Every headline gets tighter letter spacing:** `letter-spacing: -0.035em`. A DM Sans headline uses `-0.02em`, because thin sans letters crowd faster.
- Two-line headlines sit tight: line-height about 0.94 to 0.98.

### Headline rules

1. **Headline case** for headlines ("Come for the Space.") **and for every button** ("Locals Free Desk Trial", "Get Directions", "See What's Inside"). **Sentence case** for everything else: labels, plain text links, captions and body.
   - Card links also use headline case: "Explore Coworking", "Explore the Studio", "Explore the Shop".
2. **Use "&" instead of "and"** in headlines.
3. **Two-line headlines:** the first line is standard, the second line is all italic. Example: "One Community," / *"Three Exchanges"*.
4. **The home hero is the only headline that alternates** bold and italic phrase by phrase: **Come** *for the* **Space.** / *Stay* **for the** *People.* Don't copy this pattern elsewhere.
5. **One-line or long statement headlines** can be standard with no italics. For example, the home intro headline is in DM Sans regular, with the key words Work, Create and Shop in each exchange's colour.
6. **An exchange name as a heading:** "The **Work** Exchange", with the key word in that exchange's dark colour.

## Colour

| Token | Hex | Use |
| --- | --- | --- |
| Paper | `#FBFAF7` | Page background |
| Ink | `#231F20` | Main text, dark buttons (Canva brand black) |
| Soft | `#4D4A46` | Secondary text |
| Line | `#D9D5CE` | Hairlines and dividers |
| Sand | `#E9DCC8` | Small warm accents |
| Work | `#046285` | Work key words, links, accents |
| Work tint | `#DEEBEF` | Work panel background |
| Creative | `#005541` | Creative key words, links, accents |
| Creative tint | `#DEE9E6` | Creative panel background |
| Fashion (web pink) | `#D357A1` | Fashion key words, links, accents on screen |
| Fashion tint | `#F9E9F3` | Fashion panel background |
| Fashion (print pink) | `#FF66C4` | Print only (signage, flyers, swing tags). Never on the website. |

- Exchange panels use the **pale tint** as background, with the key word and link in the **dark shade of the same colour** ("green on green"). Never put dark text on the mid-tone colour; it's hard to read.
- Ink, Work and Creative match the Canva brand kit "The Exchange Noosa" exactly. Tints are 13% of each colour on white. Don't invent new brand colours.
- **The Fashion Exchange has two pinks.** The web pink `#D357A1` is for anything on screen: the website, emails, digital ads and social graphics. The print pink `#FF66C4` (the Canva pink) is for printed pieces only. The print pink is too light to read as small text on screen.

## Shape and layout

- **No hard square edges on cards and panels.** Use `border-radius: 24px` and a gap of about 14px between panels, with no heavy black outlines.
- Buttons are pills (`border-radius: 999px`), at least 48px tall.
- Content width up to 1360px, side padding `clamp(20px, 4vw, 56px)`.
- Generous white space between sections (`clamp(72px, 10vw, 140px)`).
- Floor labels read **"Street Level – Coworking & Offices"** and **"Lower Level – Studio & Shop"** (second half in soft grey).
- Two-column text blocks on desktop are justified on both edges (`text-align: justify; hyphens: auto`) from 901px up, left-aligned on phones.
- Short lists of facts (address, parking, distances) sit in neat left-aligned columns, never spread with `space-between`.
- **Photo bands:** a pale tint band (for example the Work tint trial band) has the copy and buttons stacked on the left and a 24px-rounded photo on the right; on phones the photo goes underneath.
- **"Come & Say Hi" visit card:** a warm sand card (`#F4EEE4`, 24px radius) with Jo's latte photo (TE008) on the left; headline, a two-line welcome, address, phone, email, three small white hours cards (each exchange name in its colour) and two buttons on the right. Every page ends with it, just above the footer.
- **Footer:** slim, like Bricks & More. Soft grey panel (`#F3F1EC`) with 40px rounded top corners, 14px text, four blocks (logo and one-sentence description, Opening Hours, Explore, Come & Say Hi contact) and a 13px legal row with © line, Privacy, Membership terms, Hanger rental terms and "Also by Jo Yates: Bricks & More, seller's advocacy in Noosa".
- **Opening hours** are written short: "Tue to Thu 9am–4pm" (en dash, no spaces), one day group per line.
- **FAQ sections** use click-to-open questions with FAQPage schema. In review previews they can be set open so Jo can read them; never open on the live site.
- **Cards:** only the card title is in Playfair. Prices and everything else on a card are DM Sans body text, never bigger than the title.
- **Section intros:** text beside a headline lines up with the top of the headline, never sitting higher than it.
- **Hero buttons:** on the Work page the two buttons sit side by side: "Locals: Book a Free Day" and "Visiting Noosa? Book a Desk" (same colour).
- Avoid: all-caps labels, numbered "01 / 02 / 03" markers unless the content really is a sequence, decorative gradients, identical shadowed cards, and arrows tacked onto link text.

## Photos

- **Main photo library:** Jo's Google Drive folder "1 Shared Media" (https://drive.google.com/drive/folders/1lO_ROLj8N25PyplCm0cZlgmhBdXx4fXl). Everything in it is approved for the website, including client portraits; Jo has confirmed these are there to be used. Useful folders under Media > Images:
  - **Office > Selects:** professional photos of the space (reception, offices, coworking, lounge)
  - **Selects:** studio portraits (family, maternity, kids) for The Creative Exchange
  - **Work Exchange…, Fashion Exchange…, Exchange Social…:** photos for each exchange
  - **Website Assets, Headshots, Jono's Images, Test Shoots:** extra options
  - Avoid **Stock Images** and any **Downloads** or **Clips** of other people's photos.
- **Also available:** the GHL media library (The Exchange Noosa sub-account).
- Use full-resolution files. Convert iPhone HEIC files to JPG or WebP, at most 1600px wide, before adding them to the site. GHL images can be served through the GHL resizer: `https://images.leadconnectorhq.com/image/f_webp/q_80/r_1400/u_<original file URL>`.
- Choices Jo has approved:
  - Home hero: the reception with the Exchange sign.
  - Free trial band: the desks with white drawers in front of the green and pink feature wall ("Office048 Edited" in GHL media), cropped in on the desks.
  - "Come & Say Hi" card: the latte in the mint cup held in two hands ("a TE008.jpg", Drive folder 1zBrxlSkJZIMSIrLlgpoXF2q1FLeCfWvQ).
  - Work: the bright room with windows and greenery (`office044-1.jpg`), zoomed in 25%.
  - Creative: the studio light (`p1173575.jpg`).
  - Fashion: the clothing racks.
- Never crop faces or heads. Leave only a small gap above a person's head.
- No stock photos and no AI-generated people.
- Every image needs real alt text describing what it shows.

## Words

- **Never use em dashes (—) anywhere**, in copy, FAQs, schema or alt text. Use a full stop, comma or colon instead. (En dashes stay only in time and number ranges like 9am–4pm and the floor labels.)
- **Studios are "sound treated", never "soundproofed"** (and no hyphen: "sound treated").
- Use Jo's own copy. If you write new copy, keep it plain and specific, use Australian English, and use real numbers: prices, sizes, minutes to the river or beach.
- Reviews are real Google reviews, copied word for word with the reviewer's name. Never write or edit a review. Long reviews cut to 5 lines with a "Read more" button.
- The free trial offer is **your first day is free, for Noosa locals only**. Jo doesn't give free days to holiday makers. Every mention of the free day says locals (headline "Noosa Local? Your First Day Is Free."). Visitors are offered a $45 day pass or $129 week pass with a "Book a desk" link.
- Free day buttons: "Locals Free Desk Trial" in the header and phone sticky bar, "Locals: Book a Free Day" in page sections.
- **Call buttons:** a phone number beside a Book button is always a button too ("Call 07 5448 1935", outlined pill, `btn btn-line-acc`) with a `tel:+61754481935` link so it dials when tapped. Never a plain "Or call" text link.
- Distances, always by car: **3 minutes' drive to Noosa Civic, 4 to the river, 9 to Sunshine Beach and 12 to Main Beach** (Jo, 30 Dec 2026). Use these everywhere.
- Lines Jo has approved: "Three Exchanges, One Community" (building section), "Work on the street level. / Create and shop on the lower level. / Same people, great community.", "Like working from home, but better." (Work panel).
- Booking and free-trial buttons link to the existing GHL booking pages. Keep those links working.

## SEO, GEO and AEO: non-negotiable

- **Every page is finished HTML.** Never load a page's words in with JavaScript; AI crawlers can't see them. The `loader.js` method is only for pages that don't need to rank, such as legal pages.
- **Never change the URL of a live page.** If a page has to go, add a 301 redirect to its closest match.
- Each page has: one H1, a unique title and meta description, a canonical tag pointing to `https://www.theexchangenoosa.com.au/<path>`, and structured data where it applies. Use LocalBusiness from the shared listing, plus FAQPage and Offer.
- Previews on github.io carry `<meta name="robots" content="noindex, nofollow">`. Remove it only on the live site.
- Keep Google Tag Manager (GTM-TX3QXKF6), GA4 (G-5DLDR0P31R) and the Meta pixel (4468678450068342) on every live page.
- Don't block AI crawlers (GPTBot, ClaudeBot, PerplexityBot) in robots.txt or in hosting settings.
- The full audit and migration plan is in Jo's doc "Exchange website rebuild: audit and SEO plan".

## Quality bar

- Check every page on desktop (1440px) and phone (390px) before calling it done: no sideways scrolling, nothing cut off, visible keyboard focus, and motion that respects reduced-motion settings.
- Take screenshots and look at them. Don't assume it looks right.

## Working with Jo

- Jo approves every page before anything goes live. Show her the change first: a preview link or a screenshot.
- When she has a choice to make, give her 2 or 3 options with a one-line reason for each, and your recommendation.
- Plain English and short answers. No jargon in messages to her.
- Group small edits into one commit where possible. GitHub Pages queues every push, and lots of quick pushes delay the preview.
- End commit messages with a short plain description of what changed.
