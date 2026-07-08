from datetime import datetime
import pandas as pd

from app.loader import load_data

df = load_data()

def detect_long_resolution():

    mean = df["resolution_time_hrs"].mean()

    std = df["resolution_time_hrs"].std()

    threshold = mean + (2 * std)

    anomalies = df[
        df["resolution_time_hrs"] > threshold
    ].copy()

    anomalies["reason"] = "Long Resolution Time"

    return anomalies

def detect_old_critical():

    now = pd.Timestamp.now()

    age = (
        now - df["created_at"]
    ).dt.total_seconds() / 3600

    anomalies = df[
        (df["priority"] == "Critical")
        &
        (df["status"] != "Resolved")
        &
        (age > 24)
    ].copy()

    anomalies["reason"] = "Critical Ticket Pending >24 Hours"

    return anomalies

def detect_slow_response():

    anomalies = df[
        df["response_time_hrs"] > 6
    ].copy()

    anomalies["reason"] = "Slow Initial Response"

    return anomalies

def detect_low_rating():

    anomalies = df[
        df["customer_rating"] <= 2
    ].copy()

    anomalies["reason"] = "Low Customer Rating"

    return anomalies

import pandas as pd


def detect_all_anomalies():

    anomaly_frames = [
        detect_long_resolution(),
        detect_old_critical(),
        detect_slow_response(),
        detect_low_rating()
    ]

    anomalies = pd.concat(anomaly_frames, ignore_index=True)

    if anomalies.empty:
        return []

    grouped = (
        anomalies
        .groupby("ticket_id", as_index=False)
        .agg({
            "priority": "first",
            "status": "first",
            "agent_id": "first",
            "reason": lambda x: list(sorted(set(x)))
        })
    )

    return grouped.to_dict(orient="records")
def get_anomaly_summary():
    """
    Returns a summarized view of detected anomalies.
    """

    anomalies = detect_all_anomalies()

    total = len(anomalies)

    breakdown = {}

    for anomaly in anomalies:
        for reason in anomaly["reason"]:
            breakdown[reason] = breakdown.get(reason, 0) + 1

    return {
        "total_anomalies": total,
        "breakdown": breakdown,
        "sample": anomalies[:5]
    }