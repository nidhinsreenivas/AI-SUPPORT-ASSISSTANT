from app.intent_classifier import classify_intent
from app.anomaly import get_anomaly_summary

from app.analytics import (
    get_open_tickets,
    get_total_tickets,
    get_resolved_tickets,
    get_lowest_rated_agent,
    get_average_rating,
    get_average_response_time,
    get_average_resolution_time,
    get_category_summary,
    get_priority_summary,
    get_status_summary,
    get_agent_performance,
    get_critical_unresolved,
    get_top_resolving_agent,
    get_delayed_critical_tickets,
    get_category_average_rating
)

from app.anomaly import detect_all_anomalies


def route_question(question: str):

    intent = classify_intent(question)
    routes = {
        "OPEN_TICKETS": get_open_tickets,
        "TOTAL_TICKETS": get_total_tickets,
        "RESOLVED_TICKETS": get_resolved_tickets,
        "LOWEST_RATED_AGENT": get_lowest_rated_agent,
        "AVERAGE_RATING": get_average_rating,
        "AVERAGE_RESPONSE_TIME": get_average_response_time,
        "AVERAGE_RESOLUTION_TIME": get_average_resolution_time,
        "CATEGORY_SUMMARY": get_category_summary,
        "PRIORITY_SUMMARY": get_priority_summary,
        "STATUS_SUMMARY": get_status_summary,
        "AGENT_PERFORMANCE": get_agent_performance,
        "CRITICAL_UNRESOLVED": get_critical_unresolved,
        "TOP_RESOLVING_AGENT": get_top_resolving_agent,
        "DELAYED_CRITICAL_TICKETS": get_delayed_critical_tickets,
    }

    if intent == "ANOMALIES":
        return get_anomaly_summary()

    if intent == "CATEGORY_AVERAGE_RATING":
        
        category = "Technical"

        q = question.lower()

        if "billing" in q:
            category = "Billing"

        elif "general" in q:
            category = "General"

        return get_category_average_rating(category)

    if intent in routes:
        return routes[intent]()

    return {
    "message": "I couldn't identify the requested analysis."
    }