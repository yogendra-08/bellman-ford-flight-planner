import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/flights_in_india.csv")

# Basic info
print("===== SHAPE =====")
print(df.shape)

print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

print("\n===== DATA TYPES =====")
print(df.dtypes)

print("\n===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== UNIQUE AIRLINES/COMPANIES (if column exists) =====")
for col in df.columns:
    if "airline" in col.lower() or "company" in col.lower():
        print(f"{col}: {df[col].unique()}")

print("\n===== SAMPLE ORIGIN/DESTINATION VALUES (if columns exist) =====")
for col in df.columns:
    if "source" in col.lower() or "origin" in col.lower() or "destination" in col.lower():
        print(f"{col}: {df[col].unique()[:10]}")

print("\n===== ROWS WITH NON-NUMERIC FLIGHT PRICE =====")
bad_price_rows = df[~df["Flight Price"].astype(str).str.replace(",", "", regex=False).str.isnumeric()]
print(bad_price_rows)
print("\nCount of bad rows:", len(bad_price_rows))