import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
DATA_PATH = BASE_DIR / "data" / "transit_data.csv"
PROCESSED_PATH = BASE_DIR / "data" / "processed_transit_data.csv"

df = pd.read_csv(DATA_PATH)
df = df.dropna(subset=['route_id', 'stop_id'])
df = df[df['delay_minutes'] >= 0]
df.to_csv(PROCESSED_PATH, index=False)
print("Data cleaned and saved")