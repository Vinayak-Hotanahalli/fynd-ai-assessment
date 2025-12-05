from pathlib import Path
from datetime import datetime

import pandas as pd

# project root (just going one folder up from this file)
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data"
SUBMISSIONS_CSV = DATA_PATH / "submissions.csv"


def init_storage():
    """
    just making sure the data folder + csv file exist
    """
    DATA_PATH.mkdir(parents=True, exist_ok=True)

    if not SUBMISSIONS_CSV.exists():
        df = pd.DataFrame(
            columns=[
                "timestamp",
                "rating",
                "review",
                "ai_reply",
                "ai_summary",
                "ai_actions",
            ]
        )
        df.to_csv(SUBMISSIONS_CSV, index=False)


def append_submission(rating: int, review: str, ai_reply: str, ai_summary: str, ai_actions: str):
    """
    adding one more feedback entry into the csv file
    """
    init_storage()
    ts = datetime.utcnow().isoformat()

    new_row = {
        "timestamp": ts,
        "rating": rating,
        "review": review,
        "ai_reply": ai_reply,
        "ai_summary": ai_summary,
        "ai_actions": ai_actions,
    }

    # load old stuff, add new row, save back
    old_df = pd.read_csv(SUBMISSIONS_CSV)
    updated_df = pd.concat([old_df, pd.DataFrame([new_row])], ignore_index=True)
    updated_df.to_csv(SUBMISSIONS_CSV, index=False)


def load_submissions() -> pd.DataFrame:
    """
    loads everything stored so far in submissions.csv
    """
    init_storage()
    return pd.read_csv(SUBMISSIONS_CSV)
