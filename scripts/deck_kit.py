#!/usr/bin/env python3
"""Build a brand-neutral weekly marketing deck from deck.json + brand.json.

    python3 deck_kit.py deck.json brand.json out.pptx

Every slide is drawn from scratch (16:9, one font), so any client's colours, font,
logo and labels plug in through brand.json. Slide types: cover, summary, results,
chart, why, campaign, lessons, priorities, decisions (see references/deck-structure.md).
"""
import json, re, sys, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_TICK_LABEL_POSITION
from pptx.oxml.ns import qn
from lxml import etree

try:
    from PIL import ImageFont
except ImportError:  # width guard is optional
    ImageFont = None

I = Inches
W, H = 13.333, 7.5
L, R = 0.89, 12.44          # content left / right edge (in)
CW = R - L                  # content width

DEFAULT_BRAND = {
    "name": "BRAND",
    "font": "Arial",
    "font_file": "/System/Library/Fonts/Supplemental/Arial.ttf",
    "font_file_bold": "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "logo": None,
    "footer_right": "Laporan Internal",
    "currency_units": ["rb", "jt", "juta", "pcs", "hari", "klik", "order"],
    "colors": {
        "accent": "1F3A8A", "ink": "121212", "muted": "5B6475", "soft": "E8EAF7",
        "panel": "F4F6FA", "border": "E3E8F0", "line": "D5DEEC",
        "good": "15803D", "good_bg": "E7F6EC", "bad": "C2410C", "bad_bg": "FCEDE6",
    },
    "labels": {
        "apa": "APA ARTINYA", "kenapa": "KENAPA", "langkah": "LANGKAH BERIKUTNYA",
        "masalah": "MASALAH", "penyebab": "KEMUNGKINAN PENYEBAB", "bukti": "BUKTI DI DATA",
        "status": "STATUS", "kesimpulan": "Kesimpulan:", "artinya": "Artinya:",
        "langkah_inline": "Langkah:", "catatan": "Catatan:", "yang_bagus": "▲ Yang bagus",
        "perlu_diperbaiki": "▼ Perlu diperbaiki:", "metrik": "METRIK", "arti_col": "ARTINYA",
        "do": "YANG DILAKUKAN", "watch": "YANG PERLU DILIHAT", "lesson_chip": "◆ Pelajaran",
        "priorities": ["#", "PRIORITAS", "PIC", "DEADLINE", "UKURAN BERHASIL"],
    },
}


def merge(a, b):
    out = dict(a)
    for k, v in (b or {}).items():
        out[k] = merge(a[k], v) if isinstance(v, dict) and isinstance(a.get(k), dict) else v
    return out


class Deck:
    def __init__(self, brand):
        self.b = merge(DEFAULT_BRAND, brand)
        self.c = self.b["colors"]
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = I(W), I(H)
        self.blank = self.prs.slide_layouts[6]
        self.warnings = []
        self.frames = []   # [kicker textbox, footer textbox] per slide, in build order
        self._fonts = {}

    # ---------- primitives ----------
    def rgb(self, key):
        return RGBColor.from_string(self.c.get(key, key))

    def nbsp(self, t):
        units = "|".join(map(re.escape, self.b["currency_units"]))
        return re.sub(r"(\d[\d.,]*\+?) (%s)\b" % units, "\\1\u00a0\\2", t)

    def box(self, s, x, y, w, h, fill=None, line=None, radius=0.08, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=0.75):
        sh = s.shapes.add_shape(shape, I(x), I(y), I(w), I(h))
        if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
            sh.adjustments[0] = radius
        if fill:
            sh.fill.solid(); sh.fill.fore_color.rgb = self.rgb(fill)
        else:
            sh.fill.background()
        if line:
            sh.line.color.rgb = self.rgb(line); sh.line.width = Pt(lw)
        else:
            sh.line.fill.background()
        sh.shadow.inherit = False
        return sh

    def text(self, s, x, y, w, h, runs, size=11, color="ink", bold=False,
             anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.LEFT, pad=0.1, spacing=None):
        """runs: str ('\\n' = new paragraph) or list of paragraphs, each a list of (text, bold, color)."""
        tb = s.shapes.add_textbox(I(x), I(y), I(w), I(h)); tf = tb.text_frame
        tf.word_wrap = True; tf.vertical_anchor = anchor
        tf.margin_left = tf.margin_right = I(pad); tf.margin_top = tf.margin_bottom = I(0.03)
        if isinstance(runs, str):
            paras = [[(p, bold, color)] for p in runs.split("\n")]
        elif runs and isinstance(runs[0], tuple):
            paras = [runs]
        else:
            paras = runs
        for k, pr in enumerate(paras):
            para = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
            para.alignment = align
            if spacing:
                para.space_after = Pt(spacing)
            for t, b, c in pr:
                r = para.add_run(); r.text = self.nbsp(t)
                r.font.name = self.b["font"]; r.font.size = Pt(size); r.font.bold = b
                r.font.color.rgb = self.rgb(c)
        return tb

    def line(self, s, x1, y1, x2, y2, color="line", w=1.0):
        cn = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(x1), I(y1), I(x2), I(y2))
        cn.line.color.rgb = self.rgb(color); cn.line.width = Pt(w)

    def caps(self, s, x, y, w, t, color="muted", size=8.5):
        return self.text(s, x, y, w, 0.24, t.upper(), size=size, color=color, bold=True, pad=0)

    def chip(self, s, x, y, w, label, tone):
        fill, col = {"good": ("good_bg", "good"), "bad": ("bad_bg", "bad"), "neutral": ("panel", "muted"),
                     "accent": ("soft", "accent")}[tone]
        self.box(s, x, y, w, 0.34, fill=fill, radius=0.5)
        self.text(s, x, y, w, 0.34, label, size=9, color=col, bold=True, align=PP_ALIGN.CENTER, pad=0.04)

    def width_pt(self, t, size, bold=True):
        if ImageFont is None:
            return 0
        f = self.b["font_file_bold"] if bold else self.b["font_file"]
        if not f or not os.path.exists(f):
            return 0
        key = (f, size)
        if key not in self._fonts:
            self._fonts[key] = ImageFont.truetype(f, int(size * 4))
        return self._fonts[key].getlength(t) / 4

    # ---------- page frame ----------
    def page(self, kicker=None, h1=None, h2=None):
        s = self.prs.slides.add_slide(self.blank)
        bg = s.background.fill; bg.solid(); bg.fore_color.rgb = RGBColor(255, 255, 255)
        kicker_tb = None
        if kicker is not None:
            kw = max(1.2, self.width_pt("00 · " + kicker, 10) / 72 + 0.62)
            self.box(s, L, 0.52, kw, 0.36, fill=None, line="border", radius=0.5)
            self.box(s, L + 0.17, 0.65, 0.1, 0.1, fill="accent", shape=MSO_SHAPE.OVAL)
            kicker_tb = self.text(s, L + 0.36, 0.52, kw - 0.4, 0.36, "00 · " + kicker, size=10, color="muted", bold=True, pad=0)
        if h1:
            paras = [[(h1, True, "ink")]] + ([[(h2, True, "accent")]] if h2 else [])
            self.text(s, L, 1.04, CW, 1.05, paras, size=28, anchor=MSO_ANCHOR.TOP, pad=0)
            for h in (h1, h2):
                if h and self.width_pt(h, 28) > 0.8 * CW * 72:
                    self.warnings.append(f"WARN headline too wide ({self.width_pt(h, 28) / (CW * 72):.0%}): {h}")
        # footer
        if self.b.get("logo") and os.path.exists(self.b["logo"]):
            s.shapes.add_picture(self.b["logo"], I(L), I(6.7), height=I(0.36))
            fx = L + 0.5
        else:
            fx = L
        self.text(s, fx, 6.7, 3.0, 0.36, self.b["name"], size=10, color="accent", bold=True, pad=0)
        footer_tb = self.text(s, 8.44, 6.7, 4.0, 0.36, self.b["footer_right"], size=10, color="muted", bold=True,
                              align=PP_ALIGN.RIGHT, pad=0)
        self.frames.append([kicker_tb, footer_tb])
        return s

    # ---------- reusable blocks ----------
    def tiles(self, s, tiles, x=L, y=2.25, w=7.15):
        n = len(tiles); gap = 0.25; tw = (w - gap * (n - 1)) / n
        for k, t in enumerate(tiles):
            tx = x + k * (tw + gap)
            self.box(s, tx, y, tw, 0.98, fill="FFFFFF", line="border")
            self.caps(s, tx + 0.22, y + 0.16, tw - 0.3, t["label"])
            self.text(s, tx + 0.22, y + 0.42, tw - 0.3, 0.46, t["value"], size=19, bold=True,
                      color={"good": "good", "bad": "bad", "accent": "accent"}.get(t.get("tone"), "ink"), pad=0)

    def insight(self, s, ins, x=8.34, y=2.25, w=4.1, h=3.95):
        self.box(s, x, y, w, h, fill="FFFFFF", line="border")
        self.chip(s, x + 0.3, y + 0.3, 1.9, ins["chip"], ins.get("tone", "accent"))
        lab = self.b["labels"]; yy = y + 0.85
        for k, (key, color) in enumerate((("apa", "muted"), ("kenapa", "muted"), ("langkah", "accent"))):
            if k:
                self.line(s, x + 0.3, yy - 0.08, x + w - 0.3, yy - 0.08, color="border", w=0.75)
            self.caps(s, x + 0.3, yy, w - 0.6, lab[key], color=color, size=9)
            self.text(s, x + 0.3, yy + 0.27, w - 0.6, 0.7, ins[{"apa": "apa", "kenapa": "kenapa", "langkah": "langkah"}[key]],
                      size=10, anchor=MSO_ANCHOR.TOP, pad=0)
            yy += 1.0

    def bar(self, s, parts, y=5.36, h=0.68, fill="soft"):
        """parts: list of (label, text)"""
        self.box(s, L + 0.23, y, CW - 0.46, h, fill=fill)
        runs = []
        for lab_, t in parts:
            runs += [(lab_ + " ", True, "accent"), (t + " ", False, "ink")]
        self.text(s, L + 0.23, y, CW - 0.46, h, runs, size=11, pad=0.2)

    def table(self, s, x, y, w, headers, rows, widths=None, row_h=0.42, header_h=0.4,
              aligns=None, colors=None, bold_cols=(), subs=None):
        """rows: list of lists of str; colors[r][c] optional; subs[r] = muted second line for column 0."""
        nr, nc = len(rows) + 1, len(headers)
        gf = s.shapes.add_table(nr, nc, I(x), I(y), I(w), I(header_h + row_h * len(rows)))
        tbl = gf.table
        tblPr = tbl._tbl.tblPr
        sid = tblPr.find(qn("a:tableStyleId"))
        if sid is None:
            sid = etree.SubElement(tblPr, qn("a:tableStyleId"))
        sid.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"  # No Style, No Grid
        for a in ("firstRow", "bandRow"):
            tblPr.set(a, "0")
        widths = widths or [w / nc] * nc
        for c, cw in enumerate(widths):
            tbl.columns[c].width = I(cw)
        tbl.rows[0].height = I(header_h)
        for r in range(1, nr):
            tbl.rows[r].height = I(row_h)
        aligns = aligns or (["l"] + ["r"] * (nc - 1))
        for r in range(nr):
            for c in range(nc):
                cell = tbl.cell(r, c)
                cell.fill.background()
                cell.margin_left = cell.margin_right = I(0.08); cell.margin_top = cell.margin_bottom = I(0.03)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                tf = cell.text_frame; tf.word_wrap = True
                p = tf.paragraphs[0]
                p.alignment = {"l": PP_ALIGN.LEFT, "r": PP_ALIGN.RIGHT, "c": PP_ALIGN.CENTER}[aligns[c]]
                run = p.add_run()
                if r == 0:
                    run.text = headers[c].upper(); run.font.size = Pt(8.5); run.font.bold = True
                    run.font.color.rgb = self.rgb("muted")
                else:
                    run.text = self.nbsp(str(rows[r - 1][c])); run.font.size = Pt(10.5)
                    run.font.bold = (c == 0) or (c in bold_cols)
                    col = (colors[r - 1][c] if colors and colors[r - 1][c] else "ink")
                    run.font.color.rgb = self.rgb(col)
                    if c == 0 and subs and subs[r - 1]:
                        p2 = tf.add_paragraph(); p2.alignment = p.alignment
                        r2 = p2.add_run(); r2.text = self.nbsp(subs[r - 1]); r2.font.size = Pt(9)
                        r2.font.color.rgb = self.rgb("muted"); r2.font.name = self.b["font"]
                run.font.name = self.b["font"]
                # bottom border only
                tcPr = cell._tc.get_or_add_tcPr()
                for side in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
                    ln = etree.SubElement(tcPr, qn(side), w=str(int(Pt(1 if (side == "a:lnB" and r == 0) else 0.75))))
                    if side == "a:lnB":
                        sf = etree.SubElement(ln, qn("a:solidFill"))
                        etree.SubElement(sf, qn("a:srgbClr"), val=self.c["line"] if r == 0 else self.c["border"])
                    else:
                        etree.SubElement(ln, qn("a:noFill"))
        return gf

    def chart(self, s, x, y, w, h, title, cats, vals, fmt="#,##0", note=None, skip=1):
        self.caps(s, x + 0.22, y + 0.14, w - 0.4, title)
        cd = CategoryChartData(); cd.categories = cats; cd.add_series("v", vals)
        gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, I(x + 0.2), I(y + 0.42), I(w - 0.4), I(h - 0.52), cd)
        ch = gf.chart; ch.has_legend = False; ch.has_title = False
        ch.font.name = self.b["font"]; ch.font.size = Pt(8.5); ch.font.color.rgb = self.rgb("muted")
        pl = ch.plots[0]; pl.gap_width = 55; pl.vary_by_categories = False
        se = pl.series[0]; se.format.fill.solid(); se.format.fill.fore_color.rgb = self.rgb("accent")
        va = ch.value_axis; va.has_major_gridlines = True; va.minimum_scale = 0
        va.major_gridlines.format.line.color.rgb = self.rgb("border"); va.major_gridlines.format.line.width = Pt(0.5)
        va.format.line.fill.background(); va.tick_labels.number_format = fmt; va.tick_labels.number_format_is_linked = False
        ca = ch.category_axis; ca.format.line.color.rgb = self.rgb("border")
        ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW
        ns = "http://schemas.openxmlformats.org/drawingml/2006/chart"
        anchor = ca._element.find(f"{{{ns}}}noMultiLvlLbl")
        for tag, v in (("tickLblSkip", str(skip)), ("tickMarkSkip", "1")):
            e = etree.Element(f"{{{ns}}}{tag}"); e.set("val", v)
            anchor.addprevious(e) if anchor is not None else ca._element.append(e)
        if note:
            self.text(s, x + w - 3.2, y + 0.9, 3.0, 0.24, note.upper(), size=8.5, color="bad", bold=True, pad=0,
                      align=PP_ALIGN.RIGHT)

    # ---------- slide types ----------
    def cover(self, d):
        s = self.page()
        if self.b.get("logo") and os.path.exists(self.b["logo"]):
            s.shapes.add_picture(self.b["logo"], I(L), I(0.55), height=I(0.95))
        self.text(s, 8.44, 0.55, 4.0, 0.3, "● " + d.get("label", self.b["footer_right"]), size=10, color="muted",
                  bold=True, align=PP_ALIGN.RIGHT, pad=0)
        self.text(s, L, 1.95, 11, 1.6, [[(d["title"], True, "ink")], [(d["title2"], True, "accent")]],
                  size=44, anchor=MSO_ANCHOR.TOP, pad=0)
        self.text(s, L, 3.75, 9.5, 0.7, d["scope"], size=13, color="muted", anchor=MSO_ANCHOR.TOP, pad=0)
        self.box(s, L, 5.35, 3.0, 0.03, fill="accent", shape=MSO_SHAPE.RECTANGLE)
        self.text(s, L, 5.5, 6, 0.36, d["meeting"], size=12, bold=True, pad=0)
        return s

    def summary(self, d):
        s = self.page(d["kicker"], d["h1"], d.get("h2"))
        cards = d["wins"]; n = len(cards); gap = 0.25; cw = (CW - gap * (n - 1)) / n
        has_issue = bool(d.get("issues"))
        ch = 3.1 if has_issue else 3.95
        for k, c in enumerate(cards):
            x = L + k * (cw + gap)
            self.box(s, x, 2.25, cw, ch, fill="FFFFFF", line="border")
            self.chip(s, x + 0.25, 2.47, 1.35, self.b["labels"]["yang_bagus"], "good")
            self.text(s, x + 0.25, 2.92, cw - 0.4, 0.62, c["value"], size=28, bold=True,
                      color={"good": "good", "accent": "accent", "bad": "bad"}.get(c.get("tone", "good")), pad=0)
            self.caps(s, x + 0.25, 3.56, cw - 0.4, c["label"])
            self.line(s, x + 0.25, 3.92, x + cw - 0.25, 3.92, color="border", w=0.75)
            self.text(s, x + 0.25, 4.02, cw - 0.4, 0.36, c["title"], size=12, bold=True, pad=0)
            self.text(s, x + 0.25, 4.4, cw - 0.45, ch - 2.25, c["detail"], size=10, color="muted",
                      anchor=MSO_ANCHOR.TOP, pad=0)
        if has_issue:
            self.box(s, L, 5.52, CW, 0.68, fill="bad_bg")
            runs = [(self.b["labels"]["perlu_diperbaiki"] + " ", True, "bad")]
            for it in d["issues"]:
                runs += [(it["title"] + ". ", True, "ink"), (it["detail"] + " ", False, "ink")]
            self.text(s, L + 0.25, 5.52, CW - 0.5, 0.68, runs, size=11, pad=0)
        return s

    def results(self, d):
        s = self.page(d["kicker"], d["h1"], d.get("h2"))
        self.tiles(s, d["tiles"])
        self.box(s, L, 3.48, 7.15, 2.72, fill="FFFFFF", line="border")
        if "table" in d:
            t = d["table"]; lab = self.b["labels"]
            headers = [lab["metrik"]] + t["periods"] + [lab["arti_col"]]
            rows, colors = [], []
            for r in t["rows"]:
                rows.append([r["metric"]] + r["values"] + [r["meaning"]])
                tone = {"good": "good", "bad": "bad", "neutral": "muted", "accent": "accent"}[r.get("tone", "neutral")]
                colors.append([None] * (1 + len(r["values"])) + [tone])
            n = len(rows); rh = min(0.42, (2.72 - 0.15 - 0.15 - 0.38) / n)
            self.table(s, L + 0.23, 3.6, 6.69, headers, rows, widths=[1.72, 1.08, 1.12, 1.17, 1.6],
                       row_h=rh, header_h=0.38, colors=colors, bold_cols=(len(t["periods"]),))
        else:
            c = d["chart"]
            self.chart(s, L, 3.48, 7.15, 2.72, c["title"], c["categories"], c["values"], c.get("format", "#,##0"),
                       c.get("note"), c.get("skip", 1))
        self.insight(s, d["insight"])
        return s

    def chart_slide(self, d):
        s = self.page(d["kicker"], d["h1"], d.get("h2"))
        self.box(s, L, 2.25, CW, 3.95, fill="FFFFFF", line="border")
        c = d["chart"]
        self.chart(s, L, 2.25, CW, 2.95, c["title"], c["categories"], c["values"], c.get("format", "#,##0"),
                   c.get("note"), c.get("skip", 1))
        lab = self.b["labels"]
        self.bar(s, [(lab["artinya"], d["artinya"])] + ([(lab["catatan"], d["catatan"])] if d.get("catatan") else []))
        return s

    def why(self, d):
        s = self.page(d["kicker"], d["h1"], d.get("h2"))
        lab = self.b["labels"]
        self.box(s, L, 2.25, CW, 3.95, fill="FFFFFF", line="border")
        rows = d["rows"]; y0, rh, gap = 2.78, 0.74, 0.1
        self.caps(s, 1.14, 2.44, 2.4, lab["masalah"]); self.caps(s, 3.86, 2.44, 3.0, lab["penyebab"])
        self.caps(s, 7.11, 2.44, 3.5, lab["bukti"]); self.caps(s, 10.88, 2.44, 1.3, lab["status"])
        total = len(rows) * rh + (len(rows) - 1) * gap
        self.box(s, 1.12, y0, 2.42, total, fill="soft")
        self.text(s, 1.12, y0, 2.42, total, d["problem"], size=13, color="accent", bold=True, pad=0.18)
        cy = [y0 + k * (rh + gap) + rh / 2 for k in range(len(rows))]
        self.line(s, 3.54, y0 + total / 2, 3.69, y0 + total / 2); self.line(s, 3.69, cy[0], 3.69, cy[-1])
        tones = {"Terbukti": "good", "Paling mungkin": "accent", "Ikut membantu": "accent",
                 "Belum dicek": "bad", "Bukan penyebab": "neutral"}
        for r, c in zip(rows, cy):
            y = c - rh / 2
            self.line(s, 3.69, c, 3.84, c)
            self.box(s, 3.84, y, 3.05, rh, fill="panel", line="border")
            self.text(s, 3.84, y, 3.05, rh, r["cause"], size=10.5, bold=True, pad=0.14)
            self.line(s, 6.89, c, 7.09, c)
            self.box(s, 7.09, y, 3.57, rh, fill="FFFFFF", line="border")
            self.text(s, 7.09, y, 3.57, rh, r["evidence"], size=9.5, pad=0.14)
            self.chip(s, 10.86, c - 0.17, 1.36, r["status"], tones.get(r["status"], "neutral"))
        yb = y0 + total + 0.18
        self.box(s, 1.12, yb, 11.09, 6.04 - yb, fill="soft")
        self.text(s, 1.12, yb, 11.09, 6.04 - yb, [(lab["kesimpulan"] + " ", True, "accent"), (d["conclusion"], False, "ink")],
                  size=11, pad=0.2)
        return s

    def campaign(self, d):
        s = self.page(d["kicker"], d["h1"], d.get("h2"))
        self.box(s, L, 2.25, CW, 3.95, fill="FFFFFF", line="border")
        tones = {"Tambah": "good", "Lanjut": "good", "Pertahankan": "muted", "Pantau": "muted",
                 "Hentikan": "bad", "Pangkas": "bad", "Nyalakan lagi": "accent"}
        rows, colors, subs = [], [], []
        for r in d["rows"]:
            rows.append([r["name"]] + r["cells"] + [r["decision"]])
            colors.append([None] * (1 + len(r["cells"])) + [tones.get(r["decision"], r.get("tone", "ink"))])
            subs.append(r.get("sub"))
        n = len(rows); rh = min(0.6, (5.2 - 2.4 - 0.4) / n)
        widths = d.get("widths") or ([3.0] + [(CW - 0.46 - 3.0 - 1.9) / (len(d["headers"]) - 2)] * (len(d["headers"]) - 2) + [1.9])
        self.table(s, L + 0.23, 2.4, CW - 0.46, d["headers"], rows, widths=widths, row_h=rh, header_h=0.4,
                   aligns=["l"] + ["r"] * (len(d["headers"]) - 2) + ["l"], colors=colors, subs=subs)
        lab = self.b["labels"]
        self.bar(s, [(lab["artinya"], d["artinya"]), (lab["langkah_inline"], d["langkah"])])
        return s

    def lessons(self, d):
        s = self.page(d["kicker"], d["h1"], d.get("h2"))
        cards = d["cards"]; n = len(cards); gap = 0.3; cw = (CW - gap * (n - 1)) / n
        for k, c in enumerate(cards):
            x = L + k * (cw + gap)
            self.box(s, x, 2.25, cw, 3.95, fill="FFFFFF", line="border")
            self.chip(s, x + 0.3, 2.55, 1.6, self.b["labels"]["lesson_chip"], "accent")
            self.text(s, x + 0.3, 3.05, cw - 0.5, 0.7, c["value"], size=30, color="accent", bold=True, pad=0)
            self.caps(s, x + 0.3, 3.8, cw - 0.5, c["label"])
            self.line(s, x + 0.3, 4.17, x + cw - 0.3, 4.17, color="border", w=0.75)
            self.text(s, x + 0.3, 4.27, cw - 0.55, 0.62, c["title"], size=13, bold=True, anchor=MSO_ANCHOR.TOP, pad=0)
            self.text(s, x + 0.3, 4.95, cw - 0.55, 1.15, c["detail"], size=10, color="muted", anchor=MSO_ANCHOR.TOP, pad=0)
        if d.get("footnote"):
            self.text(s, L, 6.3, CW, 0.24, d["footnote"], size=9, color="muted", pad=0)
        return s

    def priorities(self, d):
        s = self.page(d["kicker"], d["h1"], d.get("h2"))
        self.box(s, L, 2.25, CW, 3.95, fill="FFFFFF", line="border")
        rows = [[str(k + 1), r["title"], r["pic"], r["deadline"], r["success"]] for k, r in enumerate(d["rows"])]
        n = len(rows); rh = min(0.66, (6.05 - 2.4 - 0.4) / n)
        gf = self.table(s, L + 0.23, 2.4, CW - 0.46, self.b["labels"]["priorities"], rows,
                        widths=[0.5, 4.95, 1.6, 1.3, 2.74], row_h=rh, header_h=0.4,
                        aligns=["l", "l", "l", "l", "l"], subs=None, bold_cols=(1,))
        # muted detail line under each priority title
        for k, r in enumerate(d["rows"], start=1):
            if r.get("sub"):
                tf = gf.table.cell(k, 1).text_frame
                p2 = tf.add_paragraph(); r2 = p2.add_run(); r2.text = self.nbsp(r["sub"])
                r2.font.size = Pt(9); r2.font.color.rgb = self.rgb("muted"); r2.font.name = self.b["font"]
        return s

    def decisions(self, d):
        s = self.page(d["kicker"], d["h1"], d.get("h2"))
        cards = d["cards"]; n = len(cards); gap = 0.3; cw = (CW - gap * (n - 1)) / n
        lab = self.b["labels"]
        for k, c in enumerate(cards):
            x = L + k * (cw + gap)
            self.box(s, x, 2.25, cw, 3.09, fill="FFFFFF", line="border")
            self.box(s, x + 0.3, 2.55, 0.6, 0.38, fill="accent" if k == 0 else "soft", radius=0.5)
            self.text(s, x + 0.3, 2.55, 0.6, 0.38, f"{k + 1:02d}", size=11, bold=True,
                      color="FFFFFF" if k == 0 else "accent", align=PP_ALIGN.CENTER, pad=0)
            self.text(s, x + 1.05, 2.49, cw - 1.3, 0.5, c["title"], size=13, bold=True, pad=0)
            self.caps(s, x + 0.3, 3.22, cw - 0.6, lab["do"], color="accent")
            self.text(s, x + 0.3, 3.46, cw - 0.6, 0.72, c["do"], size=10, anchor=MSO_ANCHOR.TOP, pad=0)
            self.caps(s, x + 0.3, 4.24, cw - 0.6, lab["watch"])
            self.text(s, x + 0.3, 4.48, cw - 0.6, 0.72, c["watch"], size=10, anchor=MSO_ANCHOR.TOP, pad=0)
        if d.get("note"):
            self.box(s, L, 5.54, CW, 0.66, fill="soft")
            self.text(s, L + 0.3, 5.54, CW - 0.6, 0.66, d["note"], size=11, pad=0)
        return s

    def build(self, deck, out):
        makers = {"cover": self.cover, "summary": self.summary, "results": self.results, "chart": self.chart_slide,
                  "why": self.why, "campaign": self.campaign, "lessons": self.lessons,
                  "priorities": self.priorities, "decisions": self.decisions}
        for d in deck["slides"]:
            makers[d["type"]](d)
        for n, (kick, foot) in enumerate(self.frames, 1):
            if kick is not None:
                r = kick.text_frame.paragraphs[0].runs[0]; r.text = f"{n:02d}" + r.text[2:]
            if n > 1:
                r = foot.text_frame.paragraphs[0].runs[0]; r.text = f"{self.b['footer_right']}  ·  {n:02d}"
        self.prs.save(out)
        for w in self.warnings:
            print(w)
        print("saved", out, len(self.prs.slides), "slides")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    deck = json.load(open(sys.argv[1]))
    brand = json.load(open(sys.argv[2]))
    Deck(brand).build(deck, sys.argv[3])
