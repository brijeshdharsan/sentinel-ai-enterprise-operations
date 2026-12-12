
def evaluate_escalation(priority: str, sentiment: str):
    priority = priority.lower()
    sentiment = sentiment.lower()

    if priority == "critical":
        return {
            "escalated": True,
            "escalation_level": "Immediate",
            "reason": "Critical priority ticket requires immediate attention."
        }

    elif priority == "high" and sentiment == "negative":
        return {
            "escalated": True,
            "escalation_level": "Urgent",
            "reason": "High priority ticket with negative customer sentiment."
        }

    elif priority == "high":
        return {
            "escalated": True,
            "escalation_level": "High",
            "reason": "High priority ticket requires faster attention."
        }

    else:
        return {
            "escalated": False,
            "escalation_level": "Normal",
            "reason": "Ticket can follow the regular support process."
        }
