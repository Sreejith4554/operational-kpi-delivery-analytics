# Management review and KPI interpretation

## Decision sequence

1. Filter by region and workstream; confirm the selected project count.
2. Review red projects and forecast-finish variance. An adverse forecast is a discussion signal, not proof of actual delay.
3. Inspect the selected projects' open High/Critical RAID items and due dates.
4. Compare actual cost to planned cost and completed deliverables to planned deliverables at project level. A low actual cost can indicate delayed work rather than efficiency.
5. Review workstream capacity and demand. Capacity figures are whole-workstream aggregates; the fixture has no regional allocation.
6. Agree owners, actions, dates and follow-up evidence. The dashboard does not write decisions or close RAID items.

## Illustrative acceptance scenario

Selecting Europe and ERP isolates PRJ-001 and R-001. Forecast finish is 12 days after baseline finish, cost variance is -5.2%, and one open High/Critical RAID item remains. These values follow from the bundled synthetic CSVs, not an actual client.

An empty selection should show no projects, no RAID items and no capacity rows. A zero planned denominator returns a missing ratio, not an invented zero or infinity.

## Measurement plan

| Question | Indicator | Pilot evidence |
| --- | --- | --- |
| Are exceptions found earlier? | Time from adverse status to review | Timestamped status and governance records |
| Can managers trace a decision? | Exceptions with owner, action and due date | Meeting decisions and action logs |
| Is the source reliable? | Reconciled KPI and source counts | Data-quality checks and exception log |

The source contains synthetic records. Do not claim real cost or time savings without a measured baseline.
