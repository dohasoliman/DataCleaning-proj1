import pandas as pd
from visualization import visualize_data

df = pd.read_csv("dataset/healthcare.csv")

original_rows = len(df)

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

df = df.replace(["", "nan", "NaN"], pd.NA)

df["patient_name"] = df["patient_name"].str.title()

df["age"] = pd.to_numeric(df["age"], errors="coerce")
df["age"] = df["age"].astype("Int64")

df["gender"] = df["gender"].str.title()

df["condition"] = df["condition"].replace("None", "No Condition")

df["medication"] = df["medication"].str.upper()

df["visit_date"] = pd.to_datetime(
    df["visit_date"],
    format="mixed",
    errors="coerce"
)

df["cholesterol"] = pd.to_numeric(
    df["cholesterol"], errors="coerce"
).astype("Int64")

df["blood_pressure"] = df["blood_pressure"].str.strip()

df["email"] = df["email"].str.lower()

df["phone_number"] = df["phone_number"].str.strip()

df = df.drop_duplicates()

df = df.reset_index(drop=True)

print("Original rows:", original_rows)
print("Cleaned rows:", len(df))

print("\nMissing values:")
print(df.isnull().sum())

print("\nTotal missing values:", df.isnull().sum().sum())

print("\nDuplicates:", df.duplicated().sum())

print("\nData types:")
print(df.dtypes)

print("\nDataset preview:")
print(df.head())

df.to_csv("dataset/healthcare_cleaned.csv", index=False)

print("\nDataset cleaned and saved!")


visualize_data(df)
