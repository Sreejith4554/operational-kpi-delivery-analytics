# Operational KPI & Delivery Analytics

![Project overview: Operational KPI & Delivery Analytics](assets/project-banner.svg)

I built this delivery analytics model to help managers identify schedule slippage, cost variance, ageing blockers and delivery risk before governance meetings. Structured datasets, DAX measures and a lightweight Streamlit dashboard connect portfolio indicators to the project evidence behind them.

**Ownership:** Sreejith Sivakumar | KPI definition, data model, reporting design and management decision support.

The supplied datasets are synthetic and provide a repeatable baseline for exploring the metrics.

## Business problem

Raw project trackers usually contain dates, owners, budgets and statuses but do not immediately answer:

- Which projects are slipping against baseline?
- Which workstreams carry the most delivery risk?
- Where are blockers and dependencies aging?
- Is budget consumption aligned with delivery progress?
- Which items require management action this week?

The reporting model brings these measures into one view for governance and prioritisation.

## KPI model

| KPI | Definition |
|---|---|
| Milestone variance | Forecast finish minus baseline finish |
| On-time rate | Projects with forecast finish <= baseline finish / total |
| Budget variance % | (Actual cost - planned cost) / planned cost |
| High-risk count | Open RAID items rated High/Critical |
| Blocked projects | Projects with delivery status = Blocked |
| Completion % | Completed deliverables / planned deliverables |

## Architecture

```mermaid
flowchart LR
    A[Portfolio CSV] --> D[Data model]
    B[RAID CSV] --> D
    C[Resource CSV] --> D
    D --> E[KPI calculations]
    E --> F[Power BI / Streamlit]
    F --> G[Executive decisions]
```

## Repository contents

- `data/portfolio_delivery.csv`: synthetic project performance data
- `data/raid.csv`: synthetic risks/issues/actions/dependencies
- `data/resources.csv`: synthetic workstream allocation
- `power-bi/measures.dax`: example DAX measures
- `app/streamlit_app.py`: Streamlit delivery dashboard
- `docs/data-dictionary.md`: semantic definitions
- `docs/executive-story.md`: guide to interpreting indicators and presenting management exceptions

## Filter and calculation controls

The region and workstream filters apply to the project list and linked RAID items. Resource records are at workstream grain and remain whole-workstream totals for workstreams represented in the selection. Zero planned denominators display missing values rather than invalid ratios. See [management review](docs/executive-story.md) for a reproducible synthetic scenario.

## Run the dashboard

```bash
pip install -r requirements.txt
streamlit run app/streamlit_app.py
```

## Validate the calculation and filtering logic

```bash
python -m unittest discover -s tests -v
```

The tests cover the bundled data, a filtered ERP scenario, an empty selection and zero denominators. They do not prove browser or Power BI parity.

## Business value

The value is not the dashboard itself; it is the **decision layer**. The model is designed so a manager can move from portfolio status → exception → underlying project → responsible owner without manually consolidating multiple trackers.


## Portable interactive dashboard

A [standalone HTML management review](demos/portfolio-review.html) is generated from the same Python calculation functions and synthetic data. Download/open the HTML file locally to use region and workstream filtering without running Streamlit or installing a browser application. See [reproducible instructions and acceptance scenarios](docs/portable-dashboard.md). This is not a Power BI Desktop file, and it does not establish DAX runtime parity or live Streamlit verification. Related issue #1.
