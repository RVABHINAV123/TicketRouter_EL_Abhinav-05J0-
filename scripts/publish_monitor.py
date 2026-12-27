"""Publish an aggregate-only landing page and the matching Evidently report."""
import html
import json
import os
import shutil
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

reports = Path("reports")
source = max(reports.glob("monitoring_status_*.json"))
results = json.loads(source.read_text(encoding="utf-8"))
report = source.with_name(source.stem.replace("monitoring_status_", "drift_report_") + ".html")
model = json.loads(Path("metrics/fasttext.json").read_text(encoding="utf-8"))
endpoint = os.getenv("TICKETROUTER_API_URL", "http://127.0.0.1:8000/api/tickets")
host = urlparse(endpoint).hostname
demo = host in {"localhost", "127.0.0.1"}
origin = "Isolated demo with synthetic tickets" if demo else "Public demo on " + html.escape(host)
stamp = datetime.fromisoformat(results["timestamp"]).strftime("%d %b %Y, %H:%M UTC")
pretty = {"queue": "Support queue", "word_count": "Word count", "text_length": "Text length"}
rows = []
for feature in results["features"]:
    label = pretty[feature["feature"]]
    status = "Drift detected" if feature["drift_detected"] else "Stable"
    rows.append(f"""<tr><th scope="row">{label}</th><td>{feature['drift_score']:.4f}</td>
        <td>{feature['threshold']:.2f}</td><td><span class="{'warn' if feature['drift_detected'] else 'ok'}">{status}</span></td></tr>""")
assert len(rows) == 3
run = os.getenv("GITHUB_RUN_ID", "")
repo = os.getenv("GITHUB_REPOSITORY", "RVABHINAV123/TicketRouter_EL_Abhinav-05J0-")
url = f"https://github.com/{repo}/actions/" + (f"runs/{run}" if run else "workflows/monitor.yml")
out = reports / "public"
out.mkdir(parents=True, exist_ok=True)
shutil.copyfile(report, out / "evidently.html")
shutil.copyfile(source, out / "metrics.json")
page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>TicketRouter | Model monitoring</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f6f8fc;color:#17243c;font:16px/1.55 system-ui,sans-serif}}
header{{background:#111c32;color:white}}nav,main{{width:min(94%,950px);margin:auto}}nav,footer,.top{{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap}}
nav{{padding:18px 0}}nav b{{font-size:20px}}nav a{{color:#c1d2ff}}a{{color:#254cc2;text-underline-offset:4px}}
main{{padding:40px 0}}h1{{font-size:clamp(27px,5vw,40px);line-height:1.2;letter-spacing:-.04em;margin:3px 0 10px}}
p{{margin:6px 0;color:#50617b}}small{{font-weight:700;letter-spacing:.08em;color:#3855b2}}
.button{{padding:12px 17px;background:#3159d3;color:white;border-radius:8px;text-decoration:none;font-weight:600}}
section{{border:1px solid #dce3f0;background:white;border-radius:15px;margin:25px 0;padding:clamp(14px,3vw,28px)}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(144px,1fr));gap:15px}}
.stats strong{{font-size:28px;display:block;letter-spacing:-.03em}}h2{{margin:0;font-size:21px}}
table{{width:100%;border-collapse:collapse;text-align:left;font-variant-numeric:tabular-nums;font-size:clamp(12px,2.3vw,16px)}}
td,th{{padding:14px 4px;border-bottom:1px solid #e1e6ef}}thead th{{color:#596887;font-size:.88em}}
table+p{{margin-top:18px}}.warn{{color:#92420b}}.ok{{color:#087653}}td span{{font-weight:650}}
footer{{color:#53637e;font-size:14px}}@media(max-width:420px){{.stats{{grid-template-columns:1fr 1fr}}}}
</style></head>
<body><header><nav><b>TicketRouter</b><a href="{url}">View workflow run ↗</a></nav></header>
<main><div class="top"><div><small>MLOPS &nbsp; / &nbsp; EVIDENTLY</small><h1>Model monitoring</h1>
<p>{origin} · {stamp}</p></div><a class="button" href="evidently.html">Open Evidently report ↗</a></div>
<section class="stats"><div>Reference tickets<strong>{results['reference_records']:,}</strong></div>
<div>Latest tickets<strong>{results['current_records']:,}</strong></div>
<div>Features with drift<strong>{results['drifted_columns']} of {results['total_columns']}</strong></div>
<div>Test macro-F1<strong>{model['macro_f1']:.4f}</strong></div></section>
<section><h2>Distribution checks</h2><p>How recent tickets compare with the training reference.</p>
<table><thead><tr><th>Feature</th><th>Score</th><th>Threshold</th><th>Result</th></tr></thead><tbody>{''.join(rows)}</tbody></table>
<p>The sample comes from a demonstration service. Short synthetic tickets can differ substantially from training data. Drift alone cannot establish a drop in accuracy. The macro-F1 above comes from the held-out test set.</p></section>
<footer><span>Scheduled daily at 02:30 UTC · 08:00 IST</span><a href="metrics.json">View metrics JSON</a></footer></main></body></html>"""
(out / "index.html").write_text(page, encoding="utf-8")
print("Public report prepared", stamp, origin)
