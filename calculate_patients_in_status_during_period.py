import pandas as pd

df = pd.read_csv("patient_status_history.csv")

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(by=["patient_id", "date"])

df["next_date"] = df.groupby("patient_id")["date"].shift(-1)

df["next_date"] = df["next_date"].fillna(df["date"])

start = pd.to_datetime("2015-01-01")
end = pd.to_datetime("2015-12-31")

filtered = df[
    (df["status_to"] == "under_treatment") &
    (df["date"] <= end) &
    (df["next_date"] >= start)
]

result = filtered["patient_id"].nunique()

print("Patients under_treatment in 2015:", result)

result_all = df[
    (df["date"] <= end) &
    (df["next_date"] >= start)
].groupby("status_to")["patient_id"].nunique().reset_index()

print(result_all)

result_all.to_csv("patient_status_counts_2015.csv", index=False)