import pandas as pd


def clean_data(filepath):
    """
    Load and clean the dataset.

    Parameters:
        filepath (str): Path to the CSV file.

    Returns:
        pandas.DataFrame: Cleaned dataset.
    """

    # Load the CSV file
    df = pd.read_csv(filepath)

    # Remove duplicate rows
    df.drop_duplicates(inplace=True)

    # Remove rows with missing values
    df.dropna(inplace=True)

    # Convert Date column to datetime (if it exists)
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"])

    # Convert Sales column to numeric (if it exists)
    if "Sales" in df.columns:
        df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

    # Convert Stock column to numeric (if it exists)
    if "Stock" in df.columns:
        df["Stock"] = pd.to_numeric(df["Stock"], errors="coerce")

    # Remove rows that became NaN after conversion
    df.dropna(inplace=True)

    # Reset the index
    df.reset_index(drop=True, inplace=True)

    return df