---
name: aqeel-general-marketing-deck
description: Build a weekly (or monthly) marketing performance deck for a client meeting, for any brand. Pulls numbers from the client's data (ad platform exports, store orders, marketplace, CRM, offline sales), turns them into a short decision-ready deck (wins first, results per channel read left to right in time, cause-chain "why" diagrams, per-campaign tables, top 5 priorities, decisions), checks every text box and renders every slide before sharing, and drafts the team message. Use whenever the user asks for a weekly report deck, a meeting deck, a "laporan mingguan", a performance review deck, or wants last week's deck updated for this week.
---

# General marketing deck

A weekly marketing deck that a client team can read in five minutes and decide from. Brand-neutral: colours, font, logo and labels come from `brand.json`; content comes from `deck.json`; `scripts/deck_kit.py` draws every slide from scratch with python-pptx.

Read these before writing a deck:
- `references/numbers-rules.md`: how to count revenue, ROAS, CPA, weeks, and what to leave out.
- `references/writing-rules.md`: headlines, tone, what counts as "bad".
- `references/deck-structure.md`: the slide order and what goes on each slide.
- `references/qa.md`: the fit-check and render loop that must pass before anyone sees the deck.
- `references/team-message.md`: the chat message that goes out with the deck.

## Workflow

1. **Find last week's deck and any written report first.** Its priorities are this week's checklist, and its framing matters (a number that looked like a crash may already have been explained as a data bug). If the client edited the last deck, copy their edits (wording, chips, removed slides) into this one.
2. **Pull fresh data.** Export the client's tracking sheet or platform reports. Note the latest date each source has; a source that stops early is a data gap, not a drop.
3. **Set the periods.** Default: the week before last, last week (Mon–Sun) and this week so far (marked `*`, with the number of days). Tables read left to right in time.
4. **Compute** with a small script, never by hand. Keep the script in the week's folder so numbers can be re-checked. Follow `references/numbers-rules.md` (blended revenue, exclude burn accounts, split event/collab revenue, per-day figures for partial weeks).
5. **Write `deck.json`** (see `examples/deck.json`) and **`brand.json`** (see `examples/brand.json`; reuse the client's file every week).
6. **Build:** `python3 scripts/deck_kit.py deck.json brand.json out.pptx`. It warns when a headline line is wider than 80% of the box (viewers that substitute the font render wider).
7. **QA:** `python3 scripts/fitcheck.py out.pptx brand.json`, then `python3 scripts/render.py out.pptx renders/` and look at every slide. Fix and rebuild until clean. Never send a deck you have not looked at.
8. **Deliver:** name it `YYYY-MM-DD to MM-DD | <Client> Weekly Deck.pptx`, save it where the client keeps decks (ask once for the folder; upload only through the user's signed-in browser or connector), and draft the team message.

## Non-negotiables

- Conclusion first: every headline says what it means (line 1) and the evidence (line 2).
- Revenue truth is the store's paid orders, not ad-platform attribution, wherever the store has its own data.
- Only flag what is actually bad. A budget not raised yet, an unchecked number or ads without a promo are not problems.
- Only what is on our side (ads, website, creative, tracking). Do not police the client's internal follow-up.
- Full currency amounts (Rp759.000), never "0,76 jt"; only very large amounts get a unit or a column label.
- No em dashes. Plain, natural language in the client's language.
- Look at every rendered slide before calling it done.
