# This code is used to get the data from raw csv and upload it to supabase database
import pandas as pd
from src.db import get_engine

CSV_PATH = r"data/Claims Data.csv"

def load_csv_to_postgres():
    engine = get_engine()

    df = pd.read_csv(CSV_PATH)

    df.to_sql(
        name="claims_data",
        con=engine,
        schema="raw",
        if_exists="append",
        index=False,
        method="multi",
        chunksize=1000,
    )

    print("Data loaded successfully into raw.claims_data")

if __name__ == "__main__":
    load_csv_to_postgres()