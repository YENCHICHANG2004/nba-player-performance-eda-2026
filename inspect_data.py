"""
Optional helper script.
Run this after placing CSV files in data/ if you want to quickly inspect them.
"""

from pathlib import Path
import pandas as pd

csv_files = list(Path("data").glob("*.csv"))
print("CSV files:", csv_files)

for f in csv_files:
    df = pd.read_csv(f)
    print("\n", f.name, df.shape)
    print(df.head())
