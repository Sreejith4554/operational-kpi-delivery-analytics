"""Generate a dependency-free browser demo using the shared Python KPI logic."""
import argparse
import json
from pathlib import Path
import pandas as pd
from app.metrics import calculate_metrics, filtered_views, open_high_critical

ROOT=Path(__file__).resolve().parents[1]
def view_data(root=ROOT):
    portfolio=pd.read_csv(root/"data/portfolio_delivery.csv",parse_dates=["start_date","baseline_finish","forecast_finish"])
    portfolio=calculate_metrics(portfolio)
    raid=pd.read_csv(root/"data/raid.csv",parse_dates=["due_date"])
    resources=pd.read_csv(root/"data/resources.csv")
    regions=sorted(portfolio.region.unique())
    workstreams=sorted(portfolio.workstream.unique())
    views={}
    for region in ['All']+regions:
        for workstream in ['All']+workstreams:
            projects,raids,res=filtered_views(portfolio,raid,resources,regions if region=='All' else [region],workstreams if workstream=='All' else [workstream])
            open_raid=raids[raids.status.eq("Open")]
            views[json.dumps([region,workstream],separators=(',',':'))]={
                "projects":len(projects),"red":int(projects.rag_status.eq("Red").sum()),
                "avg_variance":round(float(projects.variance_days.mean()),1) if len(projects) else None,
                "high_critical":open_high_critical(raids),
                "project_rows":json.loads(projects.sort_values("project_id")[["project_id","project_name","workstream","region","rag_status","variance_days","completion_pct","budget_variance_pct","delivery_ratio"]].to_json(orient="records")),
                "raid_rows":json.loads(open_raid[["raid_id","project_id","severity","summary","owner","due_date"]].to_json(orient="records",date_format='iso')),
                "resources":json.loads(res[["workstream","capacity_fte","demand_fte"]].to_json(orient="records"))
            }
    return {"regions":regions,"workstreams":workstreams,"views":views}


TEMPLATE='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Synthetic delivery KPI dashboard with region and workstream filtering."><title>Operational KPI &amp; Delivery Analytics | Synthetic dashboard</title><style>
:root{font-family:Arial,sans-serif;--bg:#f3f6fa;--surface:#fff;--ink:#172a40;--muted:#52647a;--line:#d5e0eb;--navy:#10263f;--blue:#135cad;color:var(--ink);background:var(--bg)}*{box-sizing:border-box}body{margin:0}header{background:#10263f;color:white;padding:2rem max(1.1rem,calc((100% - 1120px)/2))}h1{font-size:clamp(28px,5vw,36px);margin:.5rem 0}main{max-width:1120px;margin:auto;padding:1.2rem}p{line-height:1.5}.eyebrow{letter-spacing:.08em;text-transform:uppercase;font-size:13px;font-weight:bold;color:#a6d0fb}section,.filterbar,.metric{background:var(--surface);border:1px solid var(--line);border-radius:11px;padding:1rem;margin-bottom:1.1rem}.filterbar{display:flex;gap:1.2rem;align-items:end;flex-wrap:wrap}.filterbar label{display:block;color:var(--muted);font-weight:bold;font-size:14px;margin-bottom:.3rem}.filterbar select{font:inherit;background:var(--surface);color:var(--ink);border:1px solid #879db4;border-radius:6px;min-height:44px;padding:.4rem .8rem;max-width:100%}.filterscope{flex:1;min-width:170px;color:var(--muted);margin:0}.metric-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:1rem}.metric strong{display:block;font-size:2rem;line-height:1.1;margin:.3rem 0}.metric span{color:var(--muted);font-size:14px}.tablewrap{overflow:auto}.tablewrap:focus-visible,select:focus-visible{outline:3px solid #006bd1;outline-offset:3px}table{border-collapse:collapse;width:100%;font-size:14px;text-align:left}td,th{padding:.75rem;vertical-align:top;border-bottom:1px solid var(--line)}thead{background:var(--bg)}.bar{width:100%;min-width:95px;display:grid;gap:4px}.indicator{height:6px;max-width:100%;border-radius:3px;background:#3573ae}.indicator.adverse{background:#b24b44}h2{font-size:21px;margin:0 0 .4rem}.muted{color:var(--muted);font-size:14px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)}@media(prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#142333;--surface:#111d2a;--ink:#eef5ff;--muted:#bac9d9;--line:#354b61;--blue:#a6d0fb}.indicator{background:#93c3f4}.indicator.adverse{background:#ee9088}}
</style></head><body><header><p class="eyebrow">Operational delivery / synthetic management review</p><h1>Operational KPI &amp; Delivery Analytics</h1><p>Filter synthetic project commitments, forecast variance, open RAID and capacity. This read-only demo uses the repository’s shared metrics and precomputes each region/workstream view. It is not a live BI system.</p></header><main><div class="filterbar"><div><label for="region">Region</label><select id="region"></select></div><div><label for="workstream">Workstream</label><select id="workstream"></select></div><p class="filterscope" id="scope" aria-live="polite"></p></div><div class="metric-grid"><div class="metric"><span>Projects</span><strong id="projects">0</strong><span>Within selection</span></div><div class="metric"><span>Red projects</span><strong id="red">0</strong><span>Recorded status</span></div><div class="metric"><span>Avg. forecast variance</span><strong id="variance">N/A</strong><span>Days vs. baseline</span></div><div class="metric"><span>Open High/Critical RAID</span><strong id="raid-count">0</strong><span>Selected projects only</span></div></div>
<section><h2>Portfolio exception review</h2><p class="muted">Positive forecast variance is adverse. Cost and delivery ratios with no planned denominator are unavailable.</p><div class="tablewrap" role="region" aria-label="Portfolio exception review table" tabindex="0"><table><thead><tr><th scope="col">Project</th><th scope="col">Status</th><th scope="col">Variance</th><th scope="col">Completion</th><th scope="col">Cost variance</th><th scope="col">Delivery ratio</th></tr></thead><tbody id="projects-body"></tbody></table></div></section>
<section><h2>Open RAID</h2><p class="muted">All open items for the selected projects, including lower severity items.</p><div class="tablewrap" role="region" aria-label="Open RAID table" tabindex="0"><table><thead><tr><th scope="col">Item</th><th scope="col">Project</th><th scope="col">Severity</th><th scope="col">Summary</th><th scope="col">Owner</th><th scope="col">Due</th></tr></thead><tbody id="raid-body"></tbody></table></div></section>
<section><h2>Workstream capacity</h2><p class="muted">Whole-workstream totals for workstreams represented in the selection. Regional allocation is not available; totals are not a regional estimate.</p><div class="tablewrap" role="region" aria-label="Capacity table" tabindex="0"><table><thead><tr><th scope="col">Workstream</th><th scope="col">Capacity FTE</th><th scope="col">Demand FTE</th><th scope="col">Gap FTE (capacity minus demand)</th></tr></thead><tbody id="resources-body"></tbody></table></div></section><p class="muted">Source: bundled synthetic CSVs. No real operational savings or project performance is claimed. The dashboard does not close RAID items or edit records.</p></main>
<script type="application/json" id="data">__DATA__</script><script>
"use strict";
const data=JSON.parse(document.getElementById("data").textContent);
const byId=id=>document.getElementById(id);
for(const [id,values] of [["region",data.regions],["workstream",data.workstreams]]){
 const sel=byId(id);for(const v of ["All",...values]){const opt=document.createElement("option");opt.textContent=v;opt.value=v;sel.append(opt)}
 sel.addEventListener("change",render);
}
function row(values){const tr=document.createElement("tr");for(const value of values){const td=document.createElement("td");td.textContent=value;tr.append(td)}return tr}
function fill(id,rows,width){const tbody=byId(id);tbody.replaceChildren(...rows);if(!rows.length){let r=row(["No records for this selection"]);r.firstChild.colSpan=width;tbody.append(r)}}
const pct=n=>n===null?"N/A":n.toFixed(1)+"%";
function render(){
 const region=byId("region").value, workstream=byId("workstream").value;
 const v=data.views[JSON.stringify([region,workstream])];
 byId("scope").textContent=region+" / "+workstream+" · "+v.projects+" projects";
 byId("projects").textContent=v.projects;byId("red").textContent=v.red;
 byId("variance").textContent=v.avg_variance===null?"N/A":v.avg_variance.toFixed(1)+" d";
 byId("raid-count").textContent=v.high_critical;
 const max=Math.max(1,...v.project_rows.map(x=>Math.abs(x.variance_days)));
 fill("projects-body",v.project_rows.map(x=>{const tr=row([x.project_id+" · "+x.project_name,x.rag_status,x.variance_days+" d",pct(x.completion_pct),pct(x.budget_variance_pct),pct(x.delivery_ratio)]);const div=document.createElement("div");div.className="bar";const span=document.createElement("span");span.textContent=x.variance_days+" d";const indicator=document.createElement("span");indicator.className="indicator"+(x.variance_days>0?" adverse":"");indicator.setAttribute("aria-hidden","true");indicator.style.width=(Math.abs(x.variance_days)/max*100)+"%";div.append(span,indicator);tr.children[2].replaceChildren(div);return tr}),6);
 fill("raid-body",v.raid_rows.map(x=>row([x.raid_id,x.project_id,x.severity,x.summary,x.owner,x.due_date.slice(0,10)])),6);
 fill("resources-body",v.resources.map(x=>row([x.workstream,x.capacity_fte.toFixed(1),x.demand_fte.toFixed(1),(x.capacity_fte-x.demand_fte).toFixed(1)])),4);
}
render();
</script></body></html>
'''
def generate(root=ROOT):
    # Escape characters that can terminate an application/json script element.
    payload=json.dumps(view_data(root),ensure_ascii=True,allow_nan=False,separators=(',',':')).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
    return TEMPLATE.replace('__DATA__',payload)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(generate(),encoding="utf-8")
