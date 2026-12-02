# Design rules (learned on the Guldbrev week 48 deck, 2 Dec 2026)

The client's verdict on the first versions: "broken design", "unnecessary dead space", "not centered", "margins and padding all over the place". These rules fix that.

## Brand
- The client's colour and logo inside the agency layout: for Guldbrev, green #3F7F22 (soft #EEF6E8), cream notes #FBF3DC, gold accent #D9A940, Guldbrev logo plus the elkiya wordmark in the footer, Plus Jakarta Sans throughout.
- Use the agency's real logo files, never a redrawn one. Cover title: "<Client> Week <n> Report"; no "Prepared <date>" line.
- Labels in Title Case, no dot or bullet in front of a label.

## Balance
- One grid for every page: 1280x720, side margins 64px, top 44px, footer 56px with a hairline on top, a 16px gap above it. Cards: 16px radius, 1px #E2E3E9 border, 16px gaps.
- **No dead space.** Never stretch a card to fill the page when its content is short. Either size it to its content or give the space to content that earns it:
  - Summary: four short number cards (number and status chip on one line, label, title, one detail line), then "What Else Happened" and "What Comes Next" lists, then the one red "To fix" bar.
  - Results: four tiles (three numbers plus the verdict), the timeline table, then a three-column strip "What It Means / Why / What We Do Next". No tall side panel.
  - Decisions: one full-width row per decision (number, question, what we need, what we watch, by when), not three tall cards.
  - Why: row height computed from the number of rows so the diagram fills the card.
- Tables may stretch rows to fill the card. With 7 rows or more use the dense row padding; with 6 or more rows in side-by-side mini tables use the compact variant and a slim stat strip instead of big tiles.
- Centre text vertically in every cell and box. Balance multi-line titles (`text-wrap: balance`). Keep dates and amounts on one line (non-breaking space between the number and "Dec", "SEK", "EUR", "points").
- Body text at least 13.5 to 14px, sub-lines 11.5px, table headers 11.5px bold muted. Text that small on a big page reads as empty.
- A note bar ("Meaning / Next") is one line where possible; two lines push a 7-row table into the footer.

## What each slide must hold
- Every "why" slide: problem box → causes → evidence → status chip → **What We Do Next** (green cell with action and date). A why without a next step is half a slide.
- Impression share: first one slide by market (Sweden, Norway, Finland, Germany, UK), then one slide per market: a slim strip (our share, top-of-page share, biggest rival), competitors week on week, our share by campaign type (Brand, Exact sell, Broad sell, Price, Competitor, Performance Max with "no search share"). Rising rival = red, falling = green.
- Month plan slides: direction by market (where it stands, direction, main lever, mode chip Scale / Clean / Shrink / Hold / Test / Check), then "clean and scale" steps, then "new campaigns and restarts", each with expected effect, cover (mandate line or approval) and date.

## Checks before sending
- `scripts/html_qa.py`: no page flagged, PDF page count equals HTML page count, text selectable.
- Look at every page at full size and at the contact sheets: equal margins left and right, no card touching the footer, no orphan words, no half-empty box.
- Grep the content script for "your", "you" when the deck talks about the client.
