import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier

from feature_engineering import preprocess_features

def train_models():
    if not os.path.exists("data/space_mining_data.csv"):
        raise FileNotFoundError("❌ Dataset not found. Run generate_dataset.py first.")

    os.makedirs("models", exist_ok=True)

    df = pd.read_csv("data/space_mining_data.csv")
    df = preprocess_features(df)

    y_profit = df["profitability_billion"]
    y_risk = (df["risk_probability"] > 60).astype(int)

    X = df.drop(["profitability_billion", "risk_probability"], axis=1)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    X_train, X_test, y_train_profit, y_test_profit = train_test_split(
        X_scaled, y_profit, test_size=0.2, random_state=42
    )

    _, _, y_train_risk, y_test_risk = train_test_split(
        X_scaled, y_risk, test_size=0.2, random_state=42
    )

    profit_model = RandomForestRegressor(n_estimators=500, max_depth=16, random_state=42)
    risk_model = RandomForestClassifier(n_estimators=500, max_depth=16, random_state=42)

    profit_model.fit(X_train, y_train_profit)
    risk_model.fit(X_train, y_train_risk)

    joblib.dump(profit_model, "models/profitability_model.pkl")
    joblib.dump(risk_model, "models/risk_model.pkl")
    joblib.dump(scaler, "models/scaler.pkl")
    joblib.dump(X.columns.tolist(), "models/feature_columns.pkl")

    print("✅ Models trained and saved successfully in models/ folder")

if __name__ == "__main__":
    train_models()
