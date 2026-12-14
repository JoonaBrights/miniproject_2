
import pandas as pd

df = pd.read_csv("00_data_source/deals_raw.csv")

profiling_summary = pd.DataFrame({
    "Data Tpye": df.dtypes,
    "Total Rows": len(df),
    "Null Count": df.isnull().sum(),
    "Zero Value count (0)": (df == 0).sum(),  
    "Unique values": df.nunique(),
    "Min": df.min(numeric_only=True),
    "Max": df.max(numeric_only=True),
    "Mean": df.mean(numeric_only=True).round(2),
})

print(profiling_summary)

print("\nSteam Ratings Verteilung")
print(df["steamRatingText"].value_counts(dropna=False))
