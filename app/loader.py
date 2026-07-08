from pathlib import Path
import pandas as pd

DATA_PATH = Path("data") / "support_tickets.csv"

REQUIRED_COLUMNS = [
    "ticket_id",
    "created_at",
    "category",
    "priority",
    "status",
    "response_time_hrs",
    "resolution_time_hrs",
    "agent_id",
    "customer_rating",
    "issue_summary",
]


def load_data():

    df = pd.read_csv(DATA_PATH)

    df["created_at"] = pd.to_datetime(
        df["created_at"],
        errors="coerce"
    )

    for col in [
        "response_time_hrs",
        "resolution_time_hrs",
        "customer_rating"
    ]:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    

    return df