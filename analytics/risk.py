def assess_risk(utilization):
    if utilization > 80:
        return "HIGH RISK"
    elif utilization > 50:
        return "MODERATE RISK"
    else:
        return "LOW RISK"
