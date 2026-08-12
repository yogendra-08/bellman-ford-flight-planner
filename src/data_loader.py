import pandas as pd


def load_flight_data(filepath: str) -> pd.DataFrame:
    """
    Loads and cleans the flight dataset.

    Args:
        filepath: Path to the raw CSV file.

    Returns:
        A cleaned pandas DataFrame with proper types.
    """
    df = pd.read_csv(filepath)

    # 1. Strip whitespace from text columns
    df["Origin"] = df["Origin"].str.strip()
    df["Destination"] = df["Destination"].str.strip()
    df["Company"] = df["Company"].str.strip()
    df["Cabin Class"] = df["Cabin Class"].str.strip()

    # 2. Convert Duration Time ("1h 55m") -> total minutes (int)
    df["Duration_Minutes"] = df["Duration Time"].apply(_parse_duration_to_minutes)

   # 3. Drop rows where Flight Price is not numeric (corrupted rows)
    price_cleaned = df["Flight Price"].astype(str).str.replace(",", "", regex=False)
    is_numeric = price_cleaned.str.isnumeric()

    if (~is_numeric).any():
        dropped_rows = df[~is_numeric]
        print(f"[WARNING] Dropping {len(dropped_rows)} corrupted row(s) with invalid Flight Price:")
        print(dropped_rows[["Origin", "Destination", "Company", "Flight Price", "Date"]])
        df = df[is_numeric].copy()
        price_cleaned = price_cleaned[is_numeric]

    df["Price_INR"] = price_cleaned.astype(int)

    # 4. Convert Date (DD-MM-YYYY) -> datetime
    df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y")

    return df


def _parse_duration_to_minutes(duration_str: str) -> int:
    """
    Converts a duration string like '1h 55m' or '2h' or '45m'
    into total minutes as an integer.
    """
    duration_str = duration_str.strip()
    hours = 0
    minutes = 0

    if "h" in duration_str:
        hours_part = duration_str.split("h")[0].strip()
        hours = int(hours_part)
        duration_str = duration_str.split("h")[1].strip()

    if "m" in duration_str:
        minutes_part = duration_str.replace("m", "").strip()
        if minutes_part:
            minutes = int(minutes_part)

    return hours * 60 + minutes


if __name__ == "__main__":
    # Quick manual test when running this file directly
    data = load_flight_data("data/raw/flights_in_india.csv")
    print(data[["Origin", "Destination", "Company", "Duration_Minutes", "Price_INR", "Date"]].head(10))
    print("\nTotal rows loaded:", len(data))
    print("Any NaNs after cleaning?\n", data.isnull().sum())