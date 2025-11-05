import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import joblib

# Load processed data
df = pd.read_csv("data/processed/customers_processed.csv")

# Define features and target
X = df[["Recency", "Frequency", "Monetary"]]
y = df["Monetary"]  # LTV proxy for now

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "models/ltv_model.pkl")

print("✅ Model trained and saved successfully!")
