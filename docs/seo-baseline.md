# SEO baseline: live site before the rebuild

Snapshot of www.theexchangenoosa.com.au taken 14 Dec 2026, before any redesign.
Jo's rule: the current SEO and AEO rank well and must not be lost. Every rebuilt page must keep its URL,
and keep or improve its title, description, H1 wording, question-and-answer content and structured data.
Re-snapshot a page's full wording from the live site just before rebuilding it.

## Every URL (keep all of these working)

| URL | Title | In sitemap | Canonical | Schema | FAQ questions |
|---|---|---|---|---|---|
| / | The Exchange Noosaville \| Creative Co-Working, Photography & Fashion | yes | yes | LocalBusiness (has placeholder logo, wrong geo) | none |
| /work-exchange | Coworking & Private Office Hire Noosaville \| The Work Exchange | yes | yes | Service + Offers | 12 (no FAQPage schema) |
| /work-exchange-office | Private Offices for Rent in Noosaville \| The Work Exchange | yes | yes | 2 blocks | 10 |
| /work-exchange/pricelist | Coworking Prices Noosaville \| Desks from $45 a Day \| The Work Exchange | yes | yes | 3 blocks | 8 |
| /work-exchange/boardroom-hire | Boardroom & Meeting Room Hire Noosa \| The Work Exchange | yes | yes | 1 block | 24 |
| /work-exchange-terms | Membership Terms & Conditions \| The Work Exchange Noosa | yes | no | none | none |
| /join/virtual-office | Virtual Office Noosa \| Business Address at The Exchange | NO | ? | ? | ? |
| /creative-exchange | Photo & Podcast Studio Hire Noosaville \| The Creative Exchange | yes | NO | none | none |
| /creative-exchange/studio-hire | Photo Studio Hire Noosa \| The Creative Exchange, Noosaville | yes | NO | FAQPage (32) | 32 |
| /creative-exchange/portrait-photography | Portrait & Headshot Photographer Noosa \| The Exchange Noosaville | yes | NO | FAQPage (12) | 30 |
| /creative-exchange/privacy | Privacy Policy \| The Exchange Noosa | yes | no | none | none |
| /archive-portrait-packages | Portrait & Brand Photography in Noosa \| Alexandra Rose Photography | yes | no | none | none |
| /thank-you | (same as archive page) | NO | no | none | none |
| /fashion-exchange | Thrift & Pre-Loved Fashion Shopping Noosa \| The Fashion Exchange | yes | yes | none | 13 (no FAQPage schema) |
| /book-collection | Free Clothes Collection in Noosa \| The Fashion Exchange | yes | NO | none | none |
| /rentals | (no title) | NO | ? | ? | ? |
| /fashion-exchange-terms | Hanger Rental Terms \| The Fashion Exchange Noosa | NO | no | none | none |
| /contact-us | Contact Us - The Exchange Noosa | yes | NO | ContactPage | none |
| /home | 301 to / | | | | |

GHL may hold more pages that are not in the sitemap: list them from GHL before launch.

## Meta descriptions (keep word for word unless Jo approves a change)

- `/` Discover in Noosaville a creative hub with co-working spaces, photography and podcast studios, and curated pre-loved fashion all under one roof.
- `/work-exchange` Coworking in Noosaville: hot desks from $45 a day, dedicated desks, a boardroom, and a private office by the half or full day from $45. Try a day free.
- `/work-exchange-office` Seven private lockable offices in Noosaville, $210 to $480 a week plus GST. All leased now: join the waitlist, or book a private office by the day from $45.
- `/work-exchange/pricelist` Simple pricing at The Work Exchange, Noosaville: day passes $45, hot desks $129 a week, dedicated desks $119 a week, private offices $210 to $480 a week plus GST.
- `/work-exchange/boardroom-hire` Private boardroom for 6 to 8 people in Noosaville. 65-inch screen, whiteboard, Wi-Fi, tea and coffee. From $50 an hour, GST included. Book online.
- `/creative-exchange` Photo studio, podcast studio and event space hire in Noosaville, from $80 an hour. Or book a portrait session with our in-house photographer.
- `/creative-exchange/studio-hire` Photo studio hire in Noosaville, plus a podcast studio and event space. From $80 an hour incl GST. Pro lighting and backdrops. Book online.
- `/creative-exchange/portrait-photography` Personal branding, headshots, family and maternity photography in Noosaville. In-house photographer, studio or on location. Book online from $450.
- `/fashion-exchange` Thrift and second hand shopping in Noosa. Curated pre-loved fashion, vintage and designer. 29 Rene St Noosaville. Open Tuesday to Sunday, free parking onsite.
- `/book-collection` Book a free clothes collection in the Noosa area. Donate your pre-loved clothing and help give fashion a second life with The Fashion Exchange.
- `/contact-us` Whether you're after a desk, a studio session, or a place to sell your clothes, we're easy to reach. Call, email, or send a message below and someone will get back to you.

## Main headings today

- `/` H1: Noosa's Creative Business Hub / Coworking · Private Offices · Studio Hire · Fashion · Events / Come For The Space. Stay For The People.
- `/work-exchange` H1: Offices, desks and coworking in Noosaville (plus 10 other H1s, a GHL fault)
- `/creative-exchange` H1: The Creative Exchange Photography & Podcast Studios
- `/creative-exchange/studio-hire` H1: Photo & Podcast Studio Hire in Noosa
- `/creative-exchange/portrait-photography` H1: Photography That Looks Like You & Makes You Feel Your Best.
- `/work-exchange-office` H1: Private Offices for Rent in Noosaville.
- `/work-exchange/boardroom-hire` H1: Noosaville Private Boardroom Hire
- `/fashion-exchange` H1: Your Newest Consignment Fashion Shopping in Noosa
- `/book-collection` H1: Free clothes collection, book your pickup
- `/contact-us` H1: Have a Question? Get In Touch

## Problems found (fix in the rebuild; each one is a gain, not a risk)

1. Many pages have several H1s (Work Exchange has 11). Rebuild with exactly one.
2. Six indexed pages have no canonical tag.
3. Home LocalBusiness schema uses a placeholder logo URL (YOUR-LOGO-URL.jpg), map pin coordinates that don't match the Google listing, and lists Facebook only.
4. Work Exchange and Fashion Exchange show FAQs but have no FAQPage schema, so answer engines miss them.
5. Price mismatches between visible text and schema on the portrait page (on-location family $895 vs $850; photo packages $1,345/$1,545 vs $1,300/$1,500 vs "$550/$750 top-up"). Jo to confirm.
6. /archive-portrait-packages and /thank-you are indexed, carry an old photographer's name in the title, and link to a mobile number.
7. Contact page schema gives the Fashion Exchange the wrong days and hours.
8. Distances differ between pages. Jo confirmed 14 Dec: 5 minutes to the river, 15 minutes to the beach. Use these everywhere.
9. Pricelist page H1 repeats the home page hero.
10. Typo "Janurary" on the Fashion Exchange page.

## More live URLs found in Search Console (not in the sitemap)

| URL | Status 14 Dec | Plan |
|---|---|---|
| /creative-exchange/podcast-studio-hire | 200, "Podcast Studio Hire Noosa & Sunshine Coast" | keep and rebuild (podcast page) |
| /rentals, /rentals-2week, /rentals-4week | 200, no title (GHL order pages) | keep working (hanger booking) |
| /work-exchange/register-interest | 200, "Join The Work Exchange" | keep or 301 to /work-exchange |
| /creative-exchange/register-interest | 200, "Photography & Studio Hire Rates" | keep or 301 to /creative-exchange/studio-hire |
| /creative-exchange/pricelist-961859, /creative-exchange/studio-rate-card | 301 to /creative-exchange/studio-hire | keep the redirects |
| /creative-exchange/pregnancy-and-newborn-photoshoot | 404 | 301 to /creative-exchange/portrait-photography |
| /booking-confirmed | 200, noindex (trial thank-you) | keep, noindex |
| /halloween-hendry | 200, no title | one-off event page (Jo, 14 Dec): drop it, 301 to / |
| /join/virtual-office | 200, indexed | keep and rebuild |

## Google Search Console, last 6 months (18 Jul to 11 Dec 2026)

1,680 clicks, 22,600 impressions, CTR 7.5%, average position 8.6.

Pages by clicks: /fashion-exchange 1,023 (16,317 impr, pos 6.8); / 365 (3,816, 8.6); /work-exchange 250 (5,481, 10.4);
/creative-exchange/studio-hire 39 (663, 13.9); /creative-exchange 12 (303, 11.3); /contact-us 9 (420, 9.6);
/creative-exchange/podcast-studio-hire 4 (72, 26.3); /work-exchange/pricelist 3 (78, 24.3); /rentals-4week 2; /rentals-2week 1;
/work-exchange/register-interest 1 (59, 20.5); /work-exchange/boardroom-hire 1 (51, 12.7); the rest under 20 impressions.

Top queries by impressions (clicks, impressions, position): op shops noosa (24, 1,018, 4.9); noosa op shops (12, 721, 5.6);
the exchange noosa (213, 607, 1.5); op shop noosa (10, 543, 5.4); op shops near me (5, 414, 8.2); noosa coworking space (10, 281, 6.1);
op shops noosaville (9, 281, 7.8); office space (0, 278, 1.0); coworking space sunshine coast (0, 271, 58.9); co working space noosa (3, 264, 9.2);
serviced office noosa (0, 214, 24.3); op shop near me (0, 189, 8.1); noosa boardroom (0, 137, 39.1); second hand shops noosa (4, 110, 5.3);
thrift stores noosa (2, 79, 4.9); serviced offices sunshine coast (0, 74, 69); coworking space noosa (10, 63, 2.3); where to sell old clothes (0, 59, 1.0);
creator studio hire (0, 41, 27.3); photography studio to hire (0, 30, 21.2); photography studio hire near me (0, 25, 10.8);
virtual office sunshine coast (0, 25, 32.3); podcast studio sunshine coast (0, 14, 38.4); hanger service (0, 16, 70.7).

## Google Keyword Planner, Australia, average monthly searches (11 to 14 Dec 2026)

op shops noosa 1,600; op shops sunshine coast 880; rent a rack 720 (national); op shop noosaville 590; preloved clothing 390;
clothing donation pick up 320 (national); family photographer sunshine coast 140; coworking space sunshine coast 110; the exchange noosa 110;
noosa photographer 90; sell my clothes 90; best op shops noosa 70; consignment clothing 70; co working space noosa 40;
coworking sunshine coast 30; meeting room hire sunshine coast 30; photography studio sunshine coast 30; podcast studio sunshine coast 30;
studio hire sunshine coast 30; headshots sunshine coast 20; virtual office sunshine coast 20; thrift shop noosa 20.
"Near me" searches (national, answered mostly by the Google Business Profile): op shop near me 368,000; coworking near me 1,000;
photography studio near me 720; podcast studio near me 170.
Too few to report: office space noosa, podcast studio noosa, photography studio noosa, studio hire noosa, headshots noosa, virtual office noosa.
