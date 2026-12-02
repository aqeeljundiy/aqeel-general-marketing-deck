"""Build a weekly deck as one HTML file (1280x720 pages) from deck JSON, then print it to a text PDF with Chrome.
    python3 deck_html.py deck.json out.html "Week 48 Report" [brand_dir]
brand_dir (default: <deck.json folder>/brand) holds PlusJakartaSans-Regular.ttf, PlusJakartaSans-Bold.ttf,
client.png (or the file named in deck["brand"]["client_logo"]) and the agency wordmark (deck["brand"]["agency_logo"],
default elkiya-word-ink.png). Colour tokens are in CSS :root; change --green/--gsoft for another client.
"""
import json, sys, html, os

deck = json.load(open(sys.argv[1]))
out = sys.argv[2]
footer_label = sys.argv[3] if len(sys.argv) > 3 else "Weekly Report"
BRAND_DIR = os.path.abspath(sys.argv[4]) if len(sys.argv) > 4 else os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "brand")
B = lambda p: "file://" + os.path.join(BRAND_DIR, p)
_bc = deck.get("brand", {})
CLIENT_LOGO = _bc.get("client_logo", "client.png")
AGENCY_LOGO = _bc.get("agency_logo", "elkiya-word-ink.png")

TONE = {"good": "good", "bad": "bad", "muted": "muted", "neutral": "muted", "accent": "green",
        "info": "info", "0158CB": "info"}
import re as _re
_NB = _re.compile(r"(\d) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|SEK|NOK|EUR|GBP|points?)\b")
E = lambda t: _NB.sub("\\1\u00a0\\2", html.escape(str(t if t is not None else "")))


def tone(t):
    return TONE.get(t or "", "ink")


def head(d, n):
    return (f'<div class="kicker">{n:02d} · {E(d["kicker"])}</div>'
            f'<h1>{E(d["h1"])}<br><span>{E(d.get("h2", ""))}</span></h1>')


def foot(n):
    return (f'<div class="foot"><div class="logos"><img class="gb" src="{B(CLIENT_LOGO)}">'
            f'<span class="sep"></span><img class="ek" src="{B(AGENCY_LOGO)}"></div>'
            f'<div class="pn">{E(footer_label)} · {n:02d}</div></div>')


def bar(parts):
    return '<div class="bar">' + " ".join(
        f'<b>{E(k)}</b> {E(v)}' for k, v in parts if v) + '</div>'


def page(inner, n, cls=""):
    return f'<section class="page {cls}">{inner}{foot(n) if n else ""}</section>'


def cover(d, n):
    return (f'<section class="page cover"><img class="cgb" src="{B(CLIENT_LOGO)}">'
            f'<div class="clabel">{E(d.get("label", ""))}</div>'
            f'<div class="cmain"><div class="ct1">{E(d["title"])}</div><div class="ct2">{E(d["title2"])}</div>'
            f'<div class="crule"></div><div class="cscope">{E(d["scope"])}</div></div>'
            f'<div class="cby">Report by <img src="{B(AGENCY_LOGO)}"></div></section>')


def summary(d, n):
    cards = "".join(
        f'<div class="card win"><div class="wtop"><div class="big {tone(c.get("tone", "good"))}">{E(c["value"])}</div>'
        f'<div class="chip good">Working</div></div>'
        f'<div class="lab">{E(c["label"])}</div><div class="rule"></div>'
        f'<div class="wt">{E(c["title"])}</div><div class="wd">{E(c["detail"])}</div></div>'
        for c in d["wins"])
    hap = "".join(f'<div class="li"><span class="dot"></span><div><div class="lt">{E(x["t"])}</div>'
                  f'<div class="ld">{E(x["d"])}</div></div></div>' for x in d.get("happened", []))
    nxt = "".join(f'<div class="li"><span class="when">{E(x["t"])}</span><div><div class="ld ink">{E(x["d"])}</div></div></div>'
                  for x in d.get("next", []))
    lower = (f'<div class="sumlow"><div class="card slist"><div class="lab">What Else Happened</div>{hap}</div>'
             f'<div class="card slist"><div class="lab green">What Comes Next</div>{nxt}</div></div>') if hap else ""
    issue = ""
    if d.get("issues"):
        it = d["issues"][0]
        issue = f'<div class="issue"><b>To fix:</b> <strong>{E(it["title"])}.</strong> {E(it["detail"])}</div>'
    return page(head(d, n) + f'<div class="body"><div class="wins">{cards}</div>{lower}{issue}</div>', n)


def results(d, n):
    tiles = "".join(f'<div class="card tile"><div class="lab">{E(t["label"])}</div>'
                    f'<div class="tv {tone(t.get("tone"))}">{E(t["value"])}</div></div>' for t in d["tiles"])
    t = d["table"]
    th = "<tr class='h'><th>Metric</th>" + "".join(f'<th class="r">{E(p)}</th>' for p in t["periods"]) + '<th class="r">Change</th></tr>'
    rows = "".join(
        f'<tr><td class="b">{E(r["metric"])}</td>' +
        "".join(f'<td class="r{" b" if i == len(r["values"]) - 1 else ""}">{E(v)}</td>' for i, v in enumerate(r["values"])) +
        f'<td class="r {tone(r.get("tone"))}">{E(r["meaning"])}</td></tr>' for r in t["rows"])
    ins = d["insight"]
    tiles += (f'<div class="card tile verdict"><div class="lab">Verdict</div>'
              f'<div class="tv {tone(ins.get("tone"))}">{E(ins["chip"])}</div></div>')
    strip = (f'<div class="card istrip"><div class="isx"><div class="lab">What It Means</div><p>{E(ins["apa"])}</p></div>'
             f'<div class="isx"><div class="lab">Why</div><p>{E(ins["kenapa"])}</p></div>'
             f'<div class="isx nx"><div class="lab green">What We Do Next</div><p>{E(ins["langkah"])}</p></div></div>')
    return page(head(d, n) + f'<div class="body"><div class="tiles t4">{tiles}</div>'
                f'<div class="card tbl"><table>{th}{rows}</table></div>{strip}</div>', n)


def why(d, n):
    rows = d["rows"]
    k = len(rows)
    st = {"Proven": "good", "Likely": "info", "Contributes": "info", "Not checked": "bad", "Not the cause": "muted"}
    gap = 12
    rh = int(min(104, (318 - (k - 1) * gap) / k))
    total = k * rh + (k - 1) * gap
    ys = [i * (rh + gap) + rh / 2 for i in range(k)]
    svg = (f'<svg class="conn" width="28" height="{total}" viewBox="0 0 28 {total}">'
           f'<line x1="0" y1="{total/2}" x2="14" y2="{total/2}"/>'
           f'<line x1="14" y1="{ys[0]}" x2="14" y2="{ys[-1]}"/>' +
           "".join(f'<line x1="14" y1="{y}" x2="28" y2="{y}"/>' for y in ys) + '</svg>')
    items = "".join(
        f'<div class="wrow" style="height:{rh}px"><div class="cause">{E(r["cause"])}</div>'
        f'<div class="evid">{E(r["evidence"])}</div>'
        f'<div class="stc"><span class="chip {st.get(r["status"], "muted")}">{E(r["status"])}</span></div>'
        f'<div class="nxt">{E(r.get("next", ""))}</div></div>'
        for r in rows)
    grid = (f'<div class="wmain"><div class="whead"><div>What Happened</div><div></div><div>Our Assumption</div>'
            f'<div>Evidence In The Data</div><div class="c">Status</div><div class="nh">What We Do Next</div></div>'
            f'<div class="wgrid"><div class="prob" style="height:{total}px">{E(d["problem"])}</div>{svg}'
            f'<div class="wrows" style="gap:{gap}px">{items}</div></div></div>')
    return page(head(d, n) + f'<div class="body"><div class="card why">{grid}'
                f'<div class="bar"><b>Conclusion:</b> {E(d["conclusion"])}</div></div></div>', n)


def campaign(d, n):
    hs = d["headers"]
    ws = d.get("widths") or [1] * len(hs)
    tot = sum(ws)
    al = d.get("aligns") or (["l"] + ["r"] * (len(hs) - 2) + ["l"])
    col = "".join(f'<col style="width:{w / tot * 100:.2f}%">' for w in ws)
    th = "<tr class='h'>" + "".join(f'<th class="{a}">{E(h)}</th>' for h, a in zip(hs, al)) + "</tr>"
    body = ""
    for r in d["rows"]:
        cells = [f'<td class="l"><div class="nm">{E(r["name"])}</div>' +
                 (f'<div class="sub">{E(r["sub"])}</div>' if r.get("sub") else "") + "</td>"]
        for v, a in zip(r["cells"], al[1:-1]):
            cells.append(f'<td class="{a}">{E(v)}</td>')
        cells.append(f'<td class="{al[-1]} dec {tone(r.get("tone"))}">{E(r["decision"])}</td>')
        body += "<tr>" + "".join(cells) + "</tr>"
    return page(head(d, n) + f'<div class="body"><div class="card ctbl{" dense" if len(d["rows"])>=7 else ""}"><table class="camp"><colgroup>{col}</colgroup>'
                f'{th}{body}</table>' + bar([("Meaning:", d.get("artinya")), ("Next:", d.get("langkah"))]) +
                '</div></div>', n)


def chart(d, n):
    c = d["chart"]
    vals = c["values"]
    mx = max(vals) * 1.18
    fmt = "%" if "%" in c.get("format", "") else ""
    bars = "".join(
        f'<div class="bc"><div class="bv">{v:g}{fmt}</div><div class="bb" style="height:{v / mx * 100:.1f}%"></div></div>'
        for v in vals)
    labs = "".join(f'<div>{E(x)}</div>' for x in c["categories"])
    return page(head(d, n) + f'<div class="body"><div class="card chart"><div class="lab">{E(c["title"])}</div>'
                f'<div class="plot">{bars}</div><div class="cats">{labs}</div>' +
                bar([("Meaning:", d.get("artinya")), ("Note:", d.get("catatan"))]) + '</div></div>', n)


def decisions(d, n):
    rows = "".join(
        f'<div class="card drow"><span class="num{" on" if i == 0 else ""}">{i + 1:02d}</span>'
        f'<div class="dt">{E(c["title"])}</div>'
        f'<div class="dcol"><div class="lab green">What We Need</div><p>{E(c["do"])}</p></div>'
        f'<div class="dcol"><div class="lab">What We Watch</div><p>{E(c["watch"])}</p></div>'
        f'<div class="dby"><div class="lab">By</div><p class="b">{E(c.get("by", ""))}</p></div></div>'
        for i, c in enumerate(d["cards"]))
    return page(head(d, n) + f'<div class="body"><div class="drows">{rows}</div>'
                f'<div class="bar note">{E(d.get("note", ""))}</div></div>', n)


def mini(t):
    hs = t["headers"]; al = t.get("aligns") or (["l"] + ["r"] * (len(hs) - 1))
    th = "<tr class='h'>" + "".join(f'<th class="{a}">{E(h)}</th>' for h, a in zip(hs, al)) + "</tr>"
    body = ""
    for r in t["rows"]:
        c = r["cells"]
        first = f'<td class="l"><div class="nm">{E(c[0])}</div>' + (f'<div class="sub">{E(r["sub"])}</div>' if r.get("sub") else "") + "</td>"
        mid = "".join(f'<td class="{a}">{E(v)}</td>' for v, a in zip(c[1:-1], al[1:-1]))
        last = f'<td class="{al[-1]} b {tone(r.get("tone"))}">{E(c[-1])}</td>'
        body += "<tr>" + first + mid + last + "</tr>"
    return (f'<div class="card mini"><div class="mt">{E(t["title"])}</div>'
            f'<table class="camp">{th}{body}</table></div>')


def region(d, n):
    tiles = ""
    if d.get("tiles"):
        tiles = '<div class="card strip">' + '<div class="sep"></div>'.join(
            f'<div class="st"><div class="lab">{E(t["label"])}</div>'
            f'<div class="sv"><span class="tv2 {tone(t.get("tone"))}">{E(t["value"])}</span>'
            f'<span class="tsub">{E(t.get("sub", ""))}</span></div></div>' for t in d["tiles"]) + '</div>'
    rows = max(len(d["left"]["rows"]), len(d["right"]["rows"]))
    dense = " dense2" if rows >= 6 else ""
    return page(head(d, n) + f'<div class="body">{tiles}<div class="two{dense}">{mini(d["left"])}{mini(d["right"])}</div>' +
                bar([("Meaning:", d.get("artinya")), ("Next:", d.get("langkah"))]) + '</div>', n)


MAKE = {"cover": cover, "summary": summary, "results": results, "why": why, "campaign": campaign,
        "chart": chart, "decisions": decisions, "region": region}

CSS = """
@font-face{font-family:PJS;src:url('%REG%');font-weight:400}
@font-face{font-family:PJS;src:url('%BOLD%');font-weight:700}
@page{size:1280px 720px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
:root{--ink:#0B0C10;--muted:#61646F;--green:#3F7F22;--gsoft:#EEF6E8;--cream:#FBF3DC;--gold:#D9A940;
--line:#E2E3E9;--panel:#F7F8FA;--good:#2E7D32;--goodbg:#E6F3DD;--bad:#C62828;--badbg:#FCEBEA;--info:#0158CB;--infobg:#E8F0FE}
html,body{background:#fff}
body{font-family:PJS,sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact;font-size:14px;line-height:1.4}
.page{width:1280px;height:720px;position:relative;padding:44px 64px 0;overflow:hidden;page-break-after:always;break-after:page;display:flex;flex-direction:column}
.kicker{align-self:flex-start;background:var(--gsoft);color:var(--green);font-weight:700;font-size:12px;padding:6px 14px;border-radius:999px;letter-spacing:.01em}
h1{text-wrap:balance;font-size:30px;line-height:1.22;font-weight:700;letter-spacing:-.015em;margin-top:14px}
h1 span{color:var(--green)}
.body{flex:1;display:flex;flex-direction:column;gap:14px;margin-top:22px;min-height:0;margin-bottom:16px}
.foot{height:56px;border-top:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;flex:none}
.logos{display:flex;align-items:center;gap:14px}.gb{height:24px}.ek{height:14px}
.sep{width:1px;height:18px;background:var(--line)}
.pn{font-size:12px;font-weight:700;color:var(--muted)}
.card{background:#fff;border:1px solid var(--line);border-radius:16px}
.lab{font-size:11px;font-weight:700;color:var(--muted);letter-spacing:.02em}
.green{color:var(--green)}.good{color:var(--good)}.bad{color:var(--bad)}.muted{color:var(--muted)}.info{color:var(--info)}.ink{color:var(--ink)}
.chip{display:inline-flex;align-items:center;justify-content:center;height:26px;padding:0 14px;border-radius:999px;font-size:12px;font-weight:700;white-space:nowrap}
.chip.good{background:var(--goodbg)}.chip.bad{background:var(--badbg)}.chip.info{background:var(--infobg)}
.chip.muted{background:var(--panel)}.chip.green{background:var(--gsoft)}.chip.ink{background:var(--panel)}
.bar{background:var(--cream);border-radius:10px;padding:12px 18px;font-size:13px;line-height:1.45}
.bar b{color:var(--green)}
/* cover */
.cover{padding:64px 80px}.cgb{height:64px;align-self:flex-start}
.clabel{position:absolute;top:84px;right:80px;font-size:14px;font-weight:700;color:var(--muted)}
.cmain{margin-top:120px}.ct1{font-size:60px;font-weight:700;line-height:1.08;letter-spacing:-.02em}
.ct2{font-size:60px;font-weight:700;line-height:1.08;color:var(--green);letter-spacing:-.02em}
.crule{width:88px;height:4px;background:var(--gold);border-radius:2px;margin:32px 0 20px}
.cscope{font-size:18px;color:var(--muted);max-width:760px}
.cby{position:absolute;left:80px;bottom:56px;display:flex;align-items:center;gap:12px;font-size:13px;font-weight:700;color:var(--muted)}
.cby img{height:16px}
/* summary */
.wins{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;flex:1}
.win{padding:22px;display:flex;flex-direction:column}
.win .chip{align-self:flex-start}
.big{font-size:44px;font-weight:700;margin-top:28px;line-height:1.05;letter-spacing:-.02em}
.win .lab{margin-top:8px}
.rule{height:1px;background:var(--line);margin:auto 0 18px}
.wt{font-size:18px;font-weight:700}.wd{font-size:14px;color:var(--muted);margin-top:8px;min-height:40px}
.issue{background:var(--badbg);border-radius:10px;padding:14px 18px;font-size:13px}
.issue b{color:var(--bad)}
/* results */
.rgrid{display:grid;grid-template-columns:1fr 340px;gap:16px}
.rleft{display:flex;flex-direction:column;gap:16px;min-height:0}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.tile{padding:16px 20px}.tv{font-size:24px;font-weight:700;margin-top:6px}
.tbl{flex:1;padding:8px 20px;display:flex;align-items:stretch}
.tbl table{width:100%;border-collapse:collapse;height:100%}
th{font-size:11px;font-weight:700;color:var(--muted);text-align:left;padding:0 10px;height:38px;border-bottom:1px solid var(--ink)}
tr.h{height:38px}
td{padding:0 10px;border-bottom:1px solid var(--line);font-size:13px;vertical-align:middle}
tr:last-child td{border-bottom:none}
.r{text-align:right}.l{text-align:left}.c{text-align:center}.b{font-weight:700}
.insight{padding:22px;display:flex;flex-direction:column}
.insight .isec{flex:1}
.insight .chip{align-self:flex-start;margin-bottom:6px}
.isec{padding:14px 0;border-bottom:1px solid var(--line)}.isec.last{border-bottom:none}
.isec p{font-size:13px;margin-top:6px}
/* campaign tables */
.ctbl{flex:1;padding:10px 22px 18px;display:flex;flex-direction:column;gap:14px}
table.camp{width:100%;border-collapse:collapse;table-layout:fixed;flex:1}
table.camp td{padding:8px 10px}
.dense table.camp td{padding:5px 10px}.dense{padding-bottom:14px}
.nm{font-weight:700;font-size:13px}.sub{font-size:11px;color:var(--muted);margin-top:2px}
td.dec{font-weight:700}
/* why */
.why{flex:1;padding:18px 24px 18px;display:flex;flex-direction:column;gap:16px}
.wmain{flex:1;display:flex;flex-direction:column;justify-content:center;gap:12px}
.whead{display:grid;grid-template-columns:230px 28px 260px 1fr 130px;column-gap:0;font-size:11px;font-weight:700;color:var(--muted)}
.whead div:nth-child(3){padding-left:16px}.whead div:nth-child(4){padding-left:16px}
.wgrid{display:grid;grid-template-columns:230px 28px 1fr;align-items:start}
.prob{background:var(--gsoft);border-radius:14px;display:flex;align-items:center;justify-content:center;text-align:center;
padding:20px 24px;font-size:17px;font-weight:700;color:var(--green);line-height:1.35;text-wrap:balance}
.conn line{stroke:var(--line);stroke-width:2}
.wrows{display:flex;flex-direction:column}
.wrow{display:grid;grid-template-columns:260px 1fr 130px;gap:0;border:1px solid var(--line);border-radius:12px;overflow:hidden}
.cause{background:var(--panel);display:flex;align-items:center;padding:0 16px;font-weight:700;font-size:13px;border-right:1px solid var(--line)}
.evid{display:flex;align-items:center;padding:0 16px;font-size:13px}
.stc{display:flex;align-items:center;justify-content:center;border-left:1px solid var(--line)}
/* chart */
.chart{flex:1;padding:18px 24px;display:flex;flex-direction:column;gap:10px}
.plot{flex:1;display:flex;align-items:flex-end;gap:14px;border-bottom:1.5px solid var(--ink);padding:0 8px;min-height:0}
.bc{flex:1;height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center}
.bv{font-size:12px;font-weight:700;margin-bottom:6px}
.bb{width:62%;background:var(--green);border-radius:6px 6px 0 0}
.cats{display:flex;gap:14px;padding:0 8px;font-size:12px;color:var(--muted);font-weight:700}
.cats div{flex:1;text-align:center}

.two{display:grid;grid-template-columns:1fr 1fr;gap:16px;flex:1;min-height:0}
.mini{padding:14px 20px 12px;display:flex;flex-direction:column}
.mt{font-size:13px;font-weight:700;margin-bottom:4px}
.mini table.camp{flex:1}
.mini table.camp td{padding:5px 8px}
.tsub{font-size:12px;color:var(--muted);margin-top:2px}
.strip{display:flex;align-items:stretch;padding:12px 22px}
.strip .st{flex:1;display:flex;flex-direction:column;justify-content:center}
.strip .sep{width:1px;background:var(--line);margin:0 22px}
.sv{display:flex;align-items:baseline;gap:10px;margin-top:2px}.tv2{font-size:20px;font-weight:700}.sv .tsub{margin-top:0}
.dense2 .mini table.camp td{padding:3px 8px}.dense2 .mini .nm{font-size:12.5px}.dense2 .mini .sub{font-size:10.5px;margin-top:0}
.dense2 .mini{padding:10px 20px 8px}.dense2 .mini th{height:30px}.dense2 .mini tr.h{height:30px}
/* decisions */
.decs{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;flex:1}
.dec.card{padding:22px;display:flex;flex-direction:column;gap:8px}
.dh{display:flex;align-items:center;gap:12px;margin-bottom:8px}
.num{width:40px;height:28px;border-radius:999px;background:var(--gsoft);color:var(--green);font-weight:700;font-size:12px;display:flex;align-items:center;justify-content:center;flex:none}
.num.on{background:var(--green);color:#fff}
.dt{font-size:16px;font-weight:700;line-height:1.3}
.dec p{font-size:15px;margin-bottom:10px;line-height:1.45}
.watch{margin-top:auto;border-top:1px solid var(--line);padding-top:16px}
.dt{font-size:18px}
.note{font-size:13px}

/* v2 layout */
.wins{flex:none}
.win{padding:18px 20px}.wtop{display:flex;align-items:flex-start;justify-content:space-between}
.win .big{margin-top:0;font-size:40px}.win .rule{margin:14px 0 12px}
.win .wd{min-height:0;font-size:13px}.win .wt{font-size:16px}
.sumlow{display:grid;grid-template-columns:1fr 1fr;gap:16px;flex:1;min-height:0}
.slist{padding:18px 22px;display:flex;flex-direction:column;justify-content:space-between}
.li{display:flex;gap:14px;align-items:flex-start;padding:10px 0;border-top:1px solid var(--line)}
.slist .lab{margin-bottom:2px}
.dot{width:8px;height:8px;border-radius:50%;background:var(--gold);margin-top:6px;flex:none}
.lt{font-size:14px;font-weight:700}.ld{font-size:13px;color:var(--muted);margin-top:2px}.ld.ink{color:var(--ink);margin-top:0;font-size:14px}
.when{flex:none;width:64px;font-size:13px;font-weight:700;color:var(--green);background:var(--gsoft);border-radius:999px;text-align:center;padding:2px 0}
.tiles.t4{grid-template-columns:repeat(4,1fr)}
.istrip{display:grid;grid-template-columns:1fr 1fr 1fr;padding:14px 4px}
.isx{padding:0 20px;border-left:1px solid var(--line)}.isx:first-child{border-left:none}
.isx p{font-size:13.5px;margin-top:4px;line-height:1.4}.isx.nx p{font-weight:700}
.whead{grid-template-columns:190px 28px 210px 1fr 104px 250px}
.wgrid{grid-template-columns:190px 28px 1fr}
.wrow{grid-template-columns:210px 1fr 104px 250px}
.nxt{display:flex;align-items:center;padding:0 16px;font-size:13.5px;font-weight:700;color:var(--green);background:var(--gsoft);border-left:1px solid var(--line)}
.whead .nh{padding-left:16px;color:var(--green)}
.cause{font-size:14px}.evid{font-size:13.5px}
.drows{display:flex;flex-direction:column;gap:14px;flex:1}
.drow{flex:1;display:grid;grid-template-columns:40px 250px 1fr 1fr 120px;gap:24px;align-items:center;padding:18px 24px}
.drow .dt{font-size:18px;font-weight:700;line-height:1.3}.drow p{font-size:14.5px;margin-top:4px;line-height:1.45}
td{font-size:14px}.nm{font-size:14px}.sub{font-size:11.5px}th{font-size:11.5px}
.bar{font-size:13.5px}
.win{padding:16px 20px}.win .big{font-size:36px}.win .rule{margin:12px 0 10px}.win .wt{font-size:15px}
.li{padding:8px 0}.slist{padding:14px 20px;justify-content:flex-start}.slist .li:first-of-type{margin-top:8px}
.lt{font-size:13.5px}.ld{font-size:12.5px}.ld.ink{font-size:13.5px}
.whead{grid-template-columns:190px 28px 200px 1fr 96px 280px}
.wrow{grid-template-columns:200px 1fr 96px 280px}
.nxt{font-size:13px;text-wrap:balance}
.slist .li{flex:1;align-items:center}.slist .li .dot{margin-top:0}
"""

pages = []
for i, d in enumerate(deck["slides"], 1):
    pages.append(MAKE[d["type"]](d, i if d["type"] != "cover" else 0))
css = CSS.replace("%REG%", B("PlusJakartaSans-Regular.ttf")).replace("%BOLD%", B("PlusJakartaSans-Bold.ttf"))
open(out, "w").write(f'<!doctype html><html><head><meta charset="utf-8"><title>Guldbrev {E(footer_label)}</title>'
                     f'<style>{css}</style></head><body>{"".join(pages)}</body></html>')
print("pages", len(pages))
