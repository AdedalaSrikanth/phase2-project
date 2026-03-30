import pandas as pd

df = pd.DataFrame({
    "age": [20, 25, 30, 35],
    "income": [30000, 35000, 40000, 45000],
    "score": [0.50, 0.65, 0.72, 0.81],
    "target": [1, 0, 1, 0],
    "group_id": [101, 102, 101, 103]
})

df.to_parquet("input.parquet", index=False)
print("Created input.parquet")