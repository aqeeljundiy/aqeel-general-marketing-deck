#!/usr/bin/env python3
"""Render every slide (or chosen ones) to PNG with macOS Quick Look, plus a contact sheet.
    python3 render.py deck.pptx out_dir [1,2,5]"""
import os, subprocess, sys, glob
from pptx import Presentation
deck, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
total = len(Presentation(deck).slides)
nums = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else list(range(1, total + 1))
for n in nums:
    p = Presentation(deck); lst = p.slides._sldIdLst
    for i, el in reversed(list(enumerate(list(lst)))):
        if i != n - 1:
            p.part.drop_rel(el.rId); lst.remove(el)
    f = os.path.join(out, f's{n:02d}.pptx'); p.save(f)
    subprocess.run(['qlmanage', '-t', '-s', '1400', '-o', out, f], capture_output=True)
    os.remove(f)
try:
    from PIL import Image
    fs = sorted(glob.glob(os.path.join(out, 's*.pptx.png'))); w, h = 700, 394
    for k in range(0, len(fs), 8):
        sheet = Image.new('RGB', (w * 2, h * 4), 'white')
        for j, f in enumerate(fs[k:k + 8]):
            sheet.paste(Image.open(f).convert('RGB').resize((w, h)), ((j % 2) * w, (j // 2) * h))
        sheet.save(os.path.join(out, f'sheet{k // 8 + 1}.png'))
except ImportError:
    pass
print('rendered', len(nums), 'slides to', out)
