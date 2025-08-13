import pandas as pd
import sqlite3
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent.parent
DATA_PATH = BASE_DIR / "data" / "transit_data.csv"
DB_PATH = BASE_DIR / "transit.db"

# Load CSV
df = pd.read_csv(DATA_PATH)

# Connect to SQLite
conn = sqlite3.connect(DB_PATH)
df.to_sql("transit_performance", conn, if_exists="replace", index=False)

print(f"Loaded {len(df)} rows into SQLite at {DB_PATH}")
conn.close()
