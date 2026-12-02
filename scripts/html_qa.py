"""Render, check and export an HTML deck from deck_html.py.
    python3 html_qa.py deck.html renders_dir out.pdf
1. Screenshots every 1280x720 page with headless Chrome into renders_dir/pNN.png, plus contact sheets.
2. Flags pages where anything is drawn in the band just above the footer line (y 652-662): text or a card
   running into the footer. Also flags ink past the right margin.
3. Prints the deck to a text PDF (Chrome --print-to-pdf, no header/footer) and confirms it has selectable text.
Look at every page image afterwards; the checks catch overflow, not ugliness.
"""
import sys, os, subprocess, re
from PIL import Image
html, out, pdf = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
n = len(re.findall(r'<section class="page', open(html).read()))
os.makedirs(out, exist_ok=True)
full = os.path.join(out, "_full.png")
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size=1280,{720*n}",
                f"--screenshot={full}", "file://" + html], capture_output=True)
im = Image.open(full); bad = []
for p in range(n):
    pg = im.crop((0, p * 720, 1280, (p + 1) * 720)); pg.save(os.path.join(out, f"p{p+1:02d}.png"))
    g = pg.convert("L")
    if p and min(g.crop((64, 652, 1216, 662)).getdata()) < 235: bad.append((p + 1, "footer band"))
    if min(g.crop((1220, 40, 1280, 650)).getdata()) < 200: bad.append((p + 1, "right margin"))
for k in range(0, n, 12):
    ch = [Image.open(os.path.join(out, f"p{i+1:02d}.png")).resize((480, 270)) for i in range(k, min(n, k + 12))]
    s = Image.new("RGB", (490 * 3, 280 * 4), "#888")
    for i, t in enumerate(ch): s.paste(t, ((i % 3) * 490, (i // 3) * 280))
    s.save(os.path.join(out, f"sheet{k//12}.png"))
os.remove(full)
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}",
                "file://" + html], capture_output=True)
try:
    import pypdfium2 as pdfium
    d = pdfium.PdfDocument(pdf); txt = d[min(1, len(d) - 1)].get_textpage().get_text_range()
    print(f"pdf pages {len(d)} (html {n}); text on page 2: {len(txt)} chars")
except ImportError:
    print("pypdfium2 missing: open the PDF and check text is selectable")
print("overflow:", bad or "none")
