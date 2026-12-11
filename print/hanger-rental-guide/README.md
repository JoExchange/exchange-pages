# Hanger rental guide and Shop My Style tile (The Fashion Exchange)

Editable source for the "Selling With Us" PDF that goes out in the hanger rental "You're booked in" emails, and the "Shop My Style" tile renters can share.

- `guide.html`: the 5-page A4 guide. Edit the words here.
- `tile.html`: the tile, in a square post (1080 x 1080) and a story (1080 x 1920).
- `img/`: photos from Jo's Drive (Fashion Exchange folders), resized to 1600px.
- `fonts/`: Playfair Display and DM Sans, stored locally so the render doesn't need the internet.
- `output/`: the finished files. Re-render after any edit:

```
node print/hanger-rental-guide/render.js
```

Wording follows the hanger rental terms (`pages/fashion-exchange-terms.html`). If the terms change, check the guide's steps 5, 6 and 9 and the FAQ page too.

These pages are print and email assets, not website pages, so they carry `noindex`.
