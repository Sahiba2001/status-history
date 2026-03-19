import pandas as pd
import numpy as np
from datetime import timedelta

patients = pd.read_csv("patients_population.csv")

print("Patients loaded:", len(patients))

statuses = [
    "registered",
    "diagnosed",
    "treatment_started",
    "under_treatment",
    "recovered"
]


rows = []
row_id = 1

for _, patient in patients.iterrows():

    patient_id = patient["patient_id"]
    iso3 = patient["iso3"]
    current_date = pd.to_datetime(patient["registration_date"])

    prev_status = statuses[0]

    for next_status in statuses[1:]:

        # simulate time between statuses
        days = np.random.randint(5, 40)
        current_date += timedelta(days=days)

        rows.append({
            "id": row_id,
            "patient_id": patient_id,
            "status_from": prev_status,
            "status_to": next_status,
            "date": current_date,
            "iso3": iso3
        })

        prev_status = next_status
        row_id += 1


status_history = pd.DataFrame(rows)

print("Generated rows:", len(status_history))

status_history.to_csv("patient_status_history.csv", index=False)

print("Saved patient_status_history.csv")