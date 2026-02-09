def approve(plan):
    approvals = {}
    for item in plan:
        if item["action"] != "keep":
            approvals[item["title"]] = True  # simulated YES
        else:
            approvals[item["title"]] = False
    return approvals
