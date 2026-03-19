import pandas as pd

df = pd.read_excel("filtered_tb_data.xlsx")

df.head()

df.columns

print(df.shape)

df["iso3"].unique()

countries = df["iso3"].dropna().unique()

print(len(countries))

import numpy as np

num_patients = 200000

patients = pd.DataFrame({
    "patient_id": [f"P{i:06}" for i in range(1, num_patients + 1)]
})

patients.head()

patients["iso3"] = np.random.choice(countries, num_patients)

print(df["date"].min())
print(df["date"].max())

from datetime import datetime, timedelta

start = datetime(2000,1,1)
end = datetime(2023,12,31)

patients["registration_date"] = [
    start + timedelta(days=np.random.randint((end-start).days))
    for _ in range(num_patients)
]

patients.to_csv("patients_population.csv", index=False)