import sys, html
sys.path.insert(0, sys.argv[1])
from data import CATS

e = html.escape
blocks = []
for c in CATS:
    for s in c["sups"]:
        n = sum(len(g[1]) for g in s["groups"])
        head = (f'<div class="sh" style="background:{c["bg"]};color:{c["ink"]}">'
                f'<b>{e(c["name"])}</b><span>{e(s["name"])} · {n} produits</span></div>')
        first = True
        for gi, (gname, items) in enumerate(s["groups"]):
            if gi == len(s["groups"]) - 1:
                items = list(items) + [("", "")] * 2
            rows = "".join(
                f'<tr><td>{e(p)}</td><td class="q"></td><td class="u">{e(u) if u else ""}</td></tr>'
                for p, u in items)
            sub = f'<div class="sub" style="color:{c["ink"]}">{e(gname)}</div>' if gname else ""
            blocks.append(f'<div class="blk">{head if first else ""}{sub}<table>{rows}</table></div>')
            first = False

doc = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>
@page{{size:A4;margin:8mm 10mm 8mm}}
*{{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{font:9pt/1.2 Inter,sans-serif;color:#2B2622;margin:0}}
.top{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1.2pt solid #4A2F1C;padding-bottom:4mm;margin-bottom:3mm}}
h1{{font-size:20pt;margin:0;font-weight:600;color:#2B2622}}
.top div{{font-size:10pt;color:#5a5048}}
.cols{{column-count:2;column-gap:7mm}}
.blk{{break-inside:avoid;margin-bottom:2.5mm}}
.sh{{display:flex;justify-content:space-between;align-items:baseline;padding:1.8mm 2.5mm;border-radius:1.5mm;margin-top:2mm}}
.sh b{{font-size:11pt;font-weight:600}}.sh span{{font-size:8.5pt}}
.sub{{font-size:8.5pt;font-weight:600;padding:2mm 1mm 0.5mm}}
table{{width:100%;border-collapse:collapse}}
td{{border-bottom:0.5pt solid #D9CFC2;padding:0.6mm 1mm;height:4.9mm}}
td.q{{width:20mm;border-left:0.5pt solid #D9CFC2;border-right:0.5pt solid #D9CFC2}}
td.u{{width:17mm;color:#7A7066;font-size:8.5pt;padding-left:2mm}}
</style></head><body>
<div class="top"><h1>Fiches de commande</h1><div>Commande du ____ / ____ / ________ &nbsp;&nbsp; Par : ______________</div></div>
<div class="cols">{"".join(blocks)}</div>
</body></html>'''
open(sys.argv[2], "w").write(doc)
