
from src.features import create_features
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, root_mean_squared_error
import joblib


# Load data
df = create_features("../data/sample_sales.csv")
# Features (inputs)
X = df[["Year", "Month", "Day", "DayOfWeek"]]

# Target (what we want to predict)
y = df["Sales"]

# Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# =============================
# Linear Regression Model
# =============================
linear_model = LinearRegression()
linear_model.fit(X_train, y_train)

linear_predictions = linear_model.predict(X_test)

linear_mae = mean_absolute_error(y_test, linear_predictions)
linear_rmse = root_mean_squared_error(y_test, linear_predictions)

print("Linear Regression")
print("MAE:", linear_mae)
print("RMSE:", linear_rmse)

# Save model
joblib.dump(linear_model, "../models/linear_model.pkl")
# =============================
# Random Forest Model
# =============================
rf_model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_train, y_train)

rf_predictions = rf_model.predict(X_test)

rf_mae = mean_absolute_error(y_test, rf_predictions)
rf_rmse = root_mean_squared_error(y_test, rf_predictions)

print("\nRandom Forest")
print("MAE:", rf_mae)
print("RMSE:", rf_rmse)

# Save model
joblib.dump(rf_model, "../models/random_forest_model.pkl")
print("\nModels saved successfully!")