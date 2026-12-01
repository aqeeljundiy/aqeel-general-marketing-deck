#!/usr/bin/env python3
"""Measure every text box and table cell with the brand font; print those whose text needs more
height than the box has.   python3 fitcheck.py deck.pptx brand.json"""
import json, sys
from pptx import Presentation
from PIL import ImageFont
EMU_PT = 12700
brand = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
FILES = {False: brand.get('font_file', '/System/Library/Fonts/Supplemental/Arial.ttf'),
         True: brand.get('font_file_bold', '/System/Library/Fonts/Supplemental/Arial Bold.ttf')}
_f = {}
def font(size, bold):
    k = (round(size * 4), bold)
    if k not in _f:
        _f[k] = ImageFont.truetype(FILES[bold], int(size * 4))
    return _f[k]
def lines(text, size, bold, width):
    f = font(size, bold); n = 0
    for para in text.split('\n'):
        cur, cnt = '', 1
        for w in para.replace(' ', ' ').split(' '):
            t = (cur + ' ' + w).strip()
            if f.getlength(t) / 4 > width and cur:
                cnt += 1; cur = w
            else:
                cur = t
        n += cnt
    return n
def need(tf, w, h):
    total = 0
    for p in tf.paragraphs:
        txt = ''.join(r.text for r in p.runs)
        if not txt or not p.runs: continue
        r0 = p.runs[0]; size = r0.font.size.pt if r0.font.size else 12
        ins = ((tf.margin_left or 91440) + (tf.margin_right or 91440)) / EMU_PT
        total += lines(txt, size, bool(r0.font.bold), w / EMU_PT - ins) * size * 1.2
    avail = (h - (tf.margin_top or 45720) - (tf.margin_bottom or 45720)) / EMU_PT
    return total, avail
bad = 0
for si, s in enumerate(Presentation(sys.argv[1]).slides, 1):
    for i, sh in enumerate(s.shapes):
        if sh.has_text_frame and sh.text_frame.text.strip():
            n, a = need(sh.text_frame, sh.width, sh.height)
            if n > a * 1.12 + 2:
                bad += 1; print(f'slide {si} [{i}] needs {n:.0f}pt has {a:.0f}pt: {sh.text_frame.text[:70]!r}')
        elif getattr(sh, 'has_table', False) and sh.has_table:
            cols = [c.width for c in sh.table.columns]
            for ri, row in enumerate(sh.table.rows):
                for ci, cell in enumerate(row.cells):
                    if cell.text.strip():
                        n, a = need(cell.text_frame, cols[ci], row.height)
                        if n > a * 1.12 + 2:
                            bad += 1; print(f'slide {si} table r{ri}c{ci} needs {n:.0f}pt has {a:.0f}pt: {cell.text[:60]!r}')
print('flags', bad)
