import pandas as pd

df = pd.read_parquet("augmented_output.parquet")
print(df)
print("\nColumns:", df.columns.tolist())
print("\nTotal rows:", len(df))