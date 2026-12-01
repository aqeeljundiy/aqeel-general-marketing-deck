# QA loop (must pass before anyone sees the deck)

1. **Build** with `scripts/deck_kit.py`. Read every `WARN headline too wide` line and shorten that headline.
2. **Fit-check** with `scripts/fitcheck.py out.pptx brand.json`. It measures every text box and table cell with the brand font (`font_file` / `font_file_bold` in brand.json) and prints the ones whose text needs more height than the box has. Single-word labels and big numbers can be false positives; everything else gets fixed by shortening the text, not by shrinking the font.
3. **Render** with `scripts/render.py out.pptx renders/` (macOS Quick Look; one PNG per slide) and **look at every slide**: overlapping text, a table cell wrapping mid-word ("PEMBELIA N"), half-empty panels, wrong period labels in table headers, stale dates from last week, colours that contradict the meaning (a rising cost shown green).
4. **Scan for stale text**: grep the deck for last week's date ranges and for any number not produced by this week's compute script.
5. Only then share. If the user's own viewer shows a problem the render missed (wider font substitution), tighten the 80% headline rule further for that client.
