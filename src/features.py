from src.data_cleaning import clean_data

def create_features(filepath):
    # Get cleaned data
    df = clean_data(filepath)

    # Extract date features
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Day"] = df["Date"].dt.day
    df["DayOfWeek"] = df["Date"].dt.dayofweek

    return df