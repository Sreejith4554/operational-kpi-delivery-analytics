# Delivery analytics maintenance instructions

Use the bundled synthetic CSVs. Keep project identity, workstream grain and RAID linkage explicit. Filters must be consistent across project and RAID figures. Resource totals are whole-workstream aggregates, not regional allocations. Do not interpret underspend as a realised benefit or undefined ratios as zero.

Run python -m unittest discover -s tests -v, check Streamlit rendering in a supported environment, and reconcile DAX definitions after metric changes. Do not claim Power BI parity without executing that report.
