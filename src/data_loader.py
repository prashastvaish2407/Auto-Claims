# This code is used to get the data from supabase and load it to a dataframe
import pandas as pd
from src.db import get_engine

TABLE_NAME = "claims_data"   # replace with your real table name

def load_data():
    query = f"SELECT * FROM {TABLE_NAME}"
    engine = get_engine()
    df = pd.read_sql(query, engine)

    if "claim_flag" not in df.columns:
        if "claim_amount" in df.columns:
            df["claim_flag"] = (df["claim_amount"] > 0).astype(int)
        else:
            raise ValueError("Neither has_claim nor claim_amount exists in the table.")

    return df