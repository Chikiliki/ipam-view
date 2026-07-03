import streamlit as st
import pandas as pd
import joblib
from datetime import datetime, timedelta

from src.predict import predict_demand

st.title("📈 Demand Forecasting")

st.write("Generate 30, 60, or 90-day demand forecasts using the trained Random Forest model.")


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


st.subheader("Single-Day Forecast")

selected_date = st.date_input(
    "Select Forecast Date",
    value=datetime.today()
)

if st.button("Generate Single-Day Forecast"):
    forecast = predict_demand(
        selected_date.year,
        selected_date.month,
        selected_date.day,
        selected_date.weekday()
    )

    st.success(
        f"Predicted Demand for {selected_date}: {round(forecast, 2)} units"
    )


st.divider()

st.subheader("Multi-Period Forecast")

forecast_period = st.selectbox(
    "Select Forecast Period",
    [30, 60, 90]
)

if st.button("Generate Forecast"):
    forecast_df = forecast_days(forecast_period)

    st.success(f"{forecast_period}-day forecast generated successfully.")

    st.dataframe(forecast_df, use_container_width=True)

    st.line_chart(
        forecast_df,
        x="Date",
        y="Forecast"
    )