import streamlit as st
import pandas as pd
import joblib
import numpy as np

from sklearn.metrics import mean_absolute_error, mean_squared_error
from src.features import create_features

st.title("📊 Model Evaluation")

st.write("Comparison of Linear Regression and Random Forest models using MAE and RMSE.")

try:
    df = create_features("data/sample_sales.csv")

    X = df[["Year", "Month", "Day", "DayOfWeek"]]
    y = df["Sales"]

    linear_model = joblib.load("models/linear_model.pkl")
    rf_model = joblib.load("models/random_forest_model.pkl")

    linear_pred = linear_model.predict(X)
    rf_pred = rf_model.predict(X)

    linear_mae = mean_absolute_error(y, linear_pred)
    rf_mae = mean_absolute_error(y, rf_pred)

    linear_rmse = np.sqrt(mean_squared_error(y, linear_pred))
    rf_rmse = np.sqrt(mean_squared_error(y, rf_pred))

    results = pd.DataFrame({
        "Model": ["Linear Regression", "Random Forest"],
        "MAE": [round(linear_mae, 2), round(rf_mae, 2)],
        "RMSE": [round(linear_rmse, 2), round(rf_rmse, 2)]
    })

    st.subheader("Evaluation Results")
    st.dataframe(results, use_container_width=True)

    st.subheader("Performance Chart")
    st.bar_chart(results.set_index("Model"))

    if rf_rmse < linear_rmse:
        st.success("Random Forest performed better based on RMSE.")
    else:
        st.success("Linear Regression performed better based on RMSE.")

except Exception as e:
    st.error(f"Evaluation error: {e}")