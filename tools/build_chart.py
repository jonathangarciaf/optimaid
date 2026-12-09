"""Fill the funding-gap chart and stats in index.html from the OCHA FTS series CSV.

Usage: python tools/build_chart.py data/fts_series_<date>.csv
The CSV comes from fts_series.py (OCHA FTS public API). Re-run after a new pull.
"""
import csv, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rows = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")) if r["scope"] == "all_plans"]
data = [(int(r["year"]), float(r["requirements_usd"]) / 1e9, float(r["funding_usd"]) / 1e9) for r in rows]
first, last = data[0], data[-1]
pct = lambda q, f: 100 * f / q
unmet = lambda q, f: 100 - pct(q, f)

W, H, L, T, R, B = 720, 380, 56, 24, 8, 36
pw, ph, vmax = W - L - R, H - T - B, 60.0
slot, bw = pw / len(data), 36
y = lambda v: T + ph - ph * v / vmax

def bar(x, y0, y1, w, r):
    return (f"M{x:.1f},{y1:.1f} L{x:.1f},{y0 + r:.1f} Q{x:.1f},{y0:.1f} {x + r:.1f},{y0:.1f} "
            f"L{x + w - r:.1f},{y0:.1f} Q{x + w:.1f},{y0:.1f} {x + w:.1f},{y0 + r:.1f} L{x + w:.1f},{y1:.1f} Z")

svg = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="chart-t chart-d" font-family="Inter, Arial, sans-serif">',
       '<title id="chart-t">Humanitarian appeal requirements, funded and unmet, 2016 to 2025</title>',
       f'<desc id="chart-d">Requirements rose from ${first[1]:.1f} billion in {first[0]} to ${last[1]:.1f} billion in {last[0]}. '
       f'The share left unmet rose from {unmet(first[1], first[2]):.0f}% to {unmet(last[1], last[2]):.0f}%.</desc>']
for g in (0, 20, 40, 60):
    svg.append(f'<line x1="{L}" x2="{W - R}" y1="{y(g):.1f}" y2="{y(g):.1f}" stroke="#D5E2DE" stroke-width="{1.5 if g == 0 else 1}"/>'
               f'<text x="{L - 8}" y="{y(g) + 5:.1f}" text-anchor="end" font-size="13" fill="#4D4D4D">${g}bn</text>')
for i, (yr, q, f) in enumerate(data):
    x = L + i * slot + (slot - bw) / 2
    tip = (f"<b>{yr}</b><br>Required: ${q:.1f}bn<br>Funded: ${f:.1f}bn ({pct(q, f):.0f}%)<br>Unmet: ${q - f:.1f}bn ({unmet(q, f):.0f}%)")
    svg.append(f'<g class="bar-group" tabindex="0" data-tip="{tip}" aria-label="{yr}: required ${q:.1f} billion, funded ${f:.1f} billion, {unmet(q, f):.0f} percent unmet">'
               f'<rect class="hit" x="{L + i * slot:.1f}" y="{T}" width="{slot:.1f}" height="{ph}"/>'
               f'<path d="{bar(x, y(f), y(0), bw, 0)}" fill="#0A5A47"/>'
               f'<path d="{bar(x, y(q), y(f) - 2, bw, 4)}" fill="#D94636"/>')
    # share of requirements left unmet, inside the red segment
    svg.append(f'<text x="{x + bw / 2:.1f}" y="{(y(q) + y(f) - 2) / 2 + 4.5:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">{unmet(q, f):.0f}%</text>')
    svg.append(f'<text x="{x + bw / 2:.1f}" y="{H - 12}" text-anchor="middle" font-size="13" fill="#4D4D4D">{yr}</text></g>')
svg.append('</svg>')
table = ['<details class="table-view"><summary>Show the data as a table</summary><table><thead><tr><th>Year</th><th>Required ($bn)</th><th>Funded ($bn)</th><th>Unmet (%)</th></tr></thead><tbody>']
table += [f'<tr><td>{yr}</td><td>{q:.1f}</td><td>{f:.1f}</td><td>{unmet(q, f):.0f}</td></tr>' for yr, q, f in data]
table.append('</tbody></table></details>')
chart = "\n".join(svg) + "\n" + "".join(table)

stats = f'''<div class="stat"><p class="n">${last[1]:.1f}bn</p><p>required by UN-coordinated appeals in {last[0]}, {last[1] / first[1]:.1f}× the {first[0]} level</p></div>
<div class="stat"><p class="n gap">{unmet(last[1], last[2]):.0f}%</p><p>unmet, the largest gap of the decade ({unmet(first[1], first[2]):.0f}% in {first[0]})</p></div>
<div class="stat"><p class="n">${last[1] - last[2]:.1f}bn</p><p>left unmet</p></div>'''

page = (ROOT / "index.html").read_text(encoding="utf-8")
page = re.sub(r"<!--CHART:START-->.*?<!--CHART:END-->", lambda m: f"<!--CHART:START-->\n{chart}\n<!--CHART:END-->", page, flags=re.S)
page = re.sub(r"<!--STATS:START-->.*?<!--STATS:END-->", lambda m: f"<!--STATS:START-->\n{stats}\n<!--STATS:END-->", page, flags=re.S)
(ROOT / "index.html").write_text(page, encoding="utf-8")
print(f"chart filled: {len(data)} years, {last[0]} unmet {unmet(last[1], last[2]):.1f}%")
