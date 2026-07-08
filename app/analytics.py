from app.loader import load_data
import pandas as pd
df = load_data()


def get_total_tickets() -> dict:
    """Return total number of tickets."""
    return {
        "total_tickets": int(len(df))
    }


def get_open_tickets() -> dict:
    """Return total open tickets."""
    count = df[df["status"] == "Open"].shape[0]

    return {
        "open_tickets": int(count)
    }


def get_resolved_tickets() -> dict:
    """Return total resolved tickets."""
    count = df[df["status"] == "Resolved"].shape[0]

    return {
        "resolved_tickets": int(count)
    }


def get_critical_unresolved() -> list:

    """Return unresolved critical tickets."""

    critical = df[
        (df["priority"] == "Critical") &
        (df["status"] != "Resolved")
    ]

    return critical[
        [
            "ticket_id",
            "priority",
            "status",
            "agent_id"
        ]
    ].to_dict(orient="records")


def get_average_rating() -> dict:
    """Return average customer rating."""

    rating = float(round(df["customer_rating"].mean(), 2))

    return {
        "average_rating": rating
    }


def get_average_resolution_time() -> dict:
    """Return average resolution time."""

    avg = float(
        round(
            df["resolution_time_hrs"].mean(),
            2
        )
    )

    return {
        "average_resolution_time": avg
    }


def get_average_response_time() -> dict:
    """Return average response time."""

    avg = float(
        round(
            df["response_time_hrs"].mean(),
            2
        )
    )

    return {
        "average_response_time": avg
    }


def get_agent_performance() -> list:
    """Return agent performance metrics."""

    performance = (
        df.groupby("agent_id")
        .agg(
            tickets=("ticket_id", "count"),
            avg_rating=("customer_rating", "mean"),
            avg_resolution=("resolution_time_hrs", "mean"),
        )
        .round(2)
        .reset_index()
    )

    # Convert NumPy values to native Python types
    performance["tickets"] = performance["tickets"].astype(int)
    performance["avg_rating"] = performance["avg_rating"].astype(float)
    performance["avg_resolution"] = performance["avg_resolution"].astype(float)

    return performance.to_dict(orient="records")


def get_lowest_rated_agent() -> dict:
    """Return the agent with the lowest average rating."""

    ratings = (
        df.groupby("agent_id")["customer_rating"]
        .mean()
        .dropna()
    )

    lowest = ratings.idxmin()

    return {
        "agent_id": lowest,
        "average_rating": float(round(ratings.min(), 2))
    }


def get_category_summary() -> dict:
    """Return ticket count by category."""

    return {
        key: int(value)
        for key, value in df["category"].value_counts().to_dict().items()
    }


def get_priority_summary() -> dict:
    """Return ticket count by priority."""

    return {
        key: int(value)
        for key, value in df["priority"].value_counts().to_dict().items()
    }


def get_status_summary() -> dict:
    """Return ticket count by status."""

    return {
        key: int(value)
        for key, value in df["status"].value_counts().to_dict().items()
    }

def get_top_resolving_agent():

    resolved = df[df["status"] == "Resolved"]

    agent_counts = (
        resolved.groupby("agent_id")
        .size()
        .sort_values(ascending=False)
    )

    return {
        "agent_id": agent_counts.index[0],
        "resolved_tickets": int(agent_counts.iloc[0])
    }
import pandas as pd

def get_delayed_critical_tickets():
    """
    Return Critical tickets that either:
    - are unresolved, OR
    - took more than 12 hours to resolve.
    """

    tickets = df[
        (df["priority"] == "Critical") &
        (
            (df["resolution_time_hrs"].isna()) |
            (df["resolution_time_hrs"] > 12)
        )
    ].copy()

    result = []

    for _, row in tickets.iterrows():

        resolution_time = row["resolution_time_hrs"]

        # Convert NaN -> None
        if pd.isna(resolution_time):
            resolution_time = None
        else:
            resolution_time = float(resolution_time)

        result.append({
            "ticket_id": row["ticket_id"],
            "priority": row["priority"],
            "status": row["status"],
            "resolution_time_hrs": resolution_time,
            "agent_id": row["agent_id"]
        })

    return result
   
def get_category_average_rating(category):

    category_df = df[
        df["category"].str.lower() == category.lower()
    ]

    rating = category_df["customer_rating"].mean()

    return {
        "category": category,
        "average_rating": float(round(rating, 2))
    }