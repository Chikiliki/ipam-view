import joblib
import pandas as pd
from datetime import datetime, timedelta


def predict_demand(year, month, day, day_of_week):
    model = joblib.load("models/random_forest_model.pkl")

    input_data = pd.DataFrame({
        "Year": [year],
        "Month": [month],
        "Day": [day],
        "DayOfWeek": [day_of_week]
    })

    prediction = model.predict(input_data)
    return prediction[0]


def forecast_days(days):
    model = joblib.load("models/random_forest_model.pkl")

    forecasts = []
    today = datetime.today()

    for i in range(days):
        future_date = today + timedelta(days=i)

        input_data = pd.DataFrame({
            "Year": [future_date.year],
            "Month": [future_date.month],
            "Day": [future_date.day],
            "DayOfWeek": [future_date.weekday()]
        })

        prediction = model.predict(input_data)[0]

        forecasts.append({
            "Date": future_date.strftime("%Y-%m-%d"),
            "Forecast": round(prediction, 2)
        })

    return pd.DataFrame(forecasts)