"""Consistent portfolio and RAID scope for the synthetic delivery dashboard."""


def calculate_metrics(portfolio):
    result = portfolio.copy()
    result["variance_days"] = (result["forecast_finish"] - result["baseline_finish"]).dt.days
    result["budget_variance_pct"] = (
        (result["actual_cost"] - result["planned_cost"])
        .div(result["planned_cost"].where(result["planned_cost"] > 0)) * 100
    ).round(1)
    result["delivery_ratio"] = (
        result["completed_deliverables"]
        .div(result["planned_deliverables"].where(result["planned_deliverables"] > 0)) * 100
    ).round(1)
    return result


def filtered_views(portfolio, raid, resources, regions, workstreams):
    projects = portfolio[
        portfolio["region"].isin(regions) & portfolio["workstream"].isin(workstreams)
    ].copy()
    scoped_raid = raid[raid["project_id"].isin(projects["project_id"])].copy()
    # Resource records are at workstream grain, not region grain. Retain the
    # whole-workstream totals for workstreams represented in the selection.
    scoped_resources = resources[resources["workstream"].isin(projects["workstream"])].copy()
    return projects, scoped_raid, scoped_resources


def open_high_critical(raid):
    return int((raid["status"].eq("Open") & raid["severity"].isin(["High", "Critical"])).sum())
