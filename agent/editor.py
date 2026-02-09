def apply_edits(sections, plan, approvals):
    refreshed = []

    for sec in sections:
        decision = next(p for p in plan if p["title"] == sec["title"])
        if decision["action"] == "merge" and approvals.get(sec["title"]):
            continue
        refreshed.append(sec)

    return refreshed
