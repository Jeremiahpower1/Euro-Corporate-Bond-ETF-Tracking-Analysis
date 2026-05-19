import pandas as pd
from datetime import datetime

df = pd.read_csv("data/raw/etf_data.csv")
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)

d1 = datetime(2023, 5, 14)
d2 = datetime(2026, 5, 14)

df = df[(df["Date"] >= d1) & (df["Date"] <= d2)].copy().reset_index(drop=True)

initial_etf   = df["iShares Core EUR Corporate Bond ETF"].iloc[0]
initial_bench = df["Bloomberg Euro Corporate Index"].iloc[0]

df["ETF Rebased"]            = ((df["iShares Core EUR Corporate Bond ETF"] / initial_etf) * 100).round(2)
df["Benchmark Rebased"]      = ((df["Bloomberg Euro Corporate Index"] / initial_bench) * 100).round(2)

df["ETF Daily Return (%)"]       = (df["ETF Rebased"].pct_change() * 100).round(2)
df["Benchmark Daily Return (%)"] = (df["Benchmark Rebased"].pct_change() * 100).round(2)

df = df[["Date", "ETF Rebased", "Benchmark Rebased", "ETF Daily Return (%)", "Benchmark Daily Return (%)"]]

df.to_csv("data/processed/ETF_analysis.csv", index=False)

print(df.head())
print(df.dtypes)