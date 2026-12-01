# aqeel-general-marketing-deck

A Claude Code skill for weekly marketing performance decks, for any brand.

- `SKILL.md`: when to use it and the workflow.
- `references/`: numbers rules (blended revenue, burn accounts, event split), writing rules, deck structure, QA loop, team message.
- `scripts/deck_kit.py`: builds the deck from `deck.json` + `brand.json` (python-pptx, 16:9, one font, every slide drawn from scratch).
- `scripts/fitcheck.py`: measures every text box with the brand font.
- `scripts/render.py`: renders slides to PNG with macOS Quick Look, plus contact sheets.
- `examples/`: a fictional brand and a full 10-slide sample deck.

```bash
python3 scripts/deck_kit.py examples/deck.json examples/brand.json out.pptx
python3 scripts/fitcheck.py out.pptx examples/brand.json
python3 scripts/render.py out.pptx renders/
```

Requires `python-pptx`, `lxml` and `Pillow`. Rendering needs macOS (`qlmanage`).

Install: clone into `~/.claude/skills/aqeel-general-marketing-deck` (or symlink).
