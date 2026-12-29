# Portable management review

The interactive [HTML dashboard source](../demos/portfolio-review.html) is generated from the same synthetic CSV fixtures and `app.metrics` functions as the Streamlit dashboard. The source embeds precomputed views for each single region/workstream combination, including All, and the browser applies the selected view without network calls, packages or external APIs.

## Reproduce

From the repository root, install the pinned analytics test prerequisites and run:

```sh
python -m pip install -r requirements-test.txt
python -m app.export_dashboard --out demos/portfolio-review.html
python -m unittest discover -s tests -v
```

Open the saved HTML file in a browser. This is a portable review tool; the Streamlit application remains the richer multi-select implementation and is not changed by the export.

## Acceptance examples

| Selection | Projects | Red | High/Critical open RAID | Average variance |
| --- | ---: | ---: | ---: | ---: |
| All / All | 12 | 2 | 5 | Computed from selected project rows |
| Europe / ERP | 1 | 0 | 1 | +12 days |
| Global / ERP | 0 | 0 | 0 | N/A |

All values derive from the synthetic source. Regional capacity allocation is not available; the dashboard deliberately labels the whole-workstream totals. The Python export tests check source parity for the baseline, selected and empty scopes and exact reproducibility. Browser interaction is verified separately in the portfolio website QA.

The [DAX example measures](../power-bi/measures.dax) document expected relationship and filter-grain assumptions. They are illustrative; no Power BI Desktop file, actual DAX engine validation, live source or refresh is claimed. Streamlit runtime and its dependency-security posture remain separate from this portable demo.
