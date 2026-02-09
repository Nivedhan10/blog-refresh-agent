def plan_changes(sections):
    plan = []

    for sec in sections:
        action = "keep"
        reason = "Section is clear and relevant."

        if sec["title"].lower() in ["flushes out toxins", "supports weight loss"]:
            action = "merge"
            reason = "Overlaps with general health benefits."

        plan.append({
            "title": sec["title"],
            "action": action,
            "reason": reason
        })

    return plan
