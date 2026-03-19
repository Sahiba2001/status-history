import pandas as pd

df = pd.read_csv("patient_status_history.csv")

df.head()

df.columns

df["date"] = pd.to_datetime(df["date"])

df = df.sort_values(by=["patient_id", "date"])

df["prev_date"] = df.groupby("patient_id")["date"].shift(1)

df["duration_days"] = (df["date"] - df["prev_date"]).dt.days

df_clean = df.dropna(subset=["duration_days"])

df_clean["transition"] = df_clean["status_from"] + " → " + df_clean["status_to"]

result = df_clean.groupby("transition")["duration_days"].agg(
    avg_days="mean",
    median_days="median"
).reset_index()

print(result)

result.to_csv("status_duration_metrics.csv", index=False)