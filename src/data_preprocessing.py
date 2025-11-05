import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from datetime import datetime

def load_data(file_path):
    return pd.read_csv(file_path, parse_dates=["signup_date","last_order_date"])

def calculate_rfm(df):
    today = df["last_order_date"].max() + pd.Timedelta(days=1)

    df["Recency"] = (today - df["last_order_date"]).dt.days
    df["Frequency"] = df["total_orders"]
    df["Monetary"] = df["total_spent"]

    # RFM scoring (higher = better customer)
    df['R_rank'] = pd.qcut(df['Recency'], 5, labels=[5,4,3,2,1])
    df['F_rank'] = pd.qcut(df['Frequency'], 5, labels=[1,2,3,4,5])
    df['M_rank'] = pd.qcut(df['Monetary'], 5, labels=[1,2,3,4,5])

    df['RFM_score'] = df['R_rank'].astype(int) + df['F_rank'].astype(int) + df['M_rank'].astype(int)

    return df

def scale_features(df):
    features = ["Recency", "Frequency", "Monetary"]
    
    scaler = StandardScaler()
    df_scaled = df.copy()
    df_scaled[features] = scaler.fit_transform(df[features])

    return df_scaled, scaler

def preprocess_data(raw_file="data/raw/customers_raw.csv", save=True):
    df = load_data(raw_file)

    # Create RFM Features
    df = calculate_rfm(df)

    # Scale required clustering features
    df_scaled, scaler = scale_features(df)

    if save:
        df_scaled.to_csv("data/processed/customers_processed.csv", index=False)
        print("✅ Preprocessing complete → data/processed/customers_processed.csv")
    
    return df_scaled, scaler

if __name__ == "__main__":
    preprocess_data()
