import os
import pandas as pd
import joblib
from feature_engineering import preprocess_features

def predict_profitability():
    os.makedirs("outputs", exist_ok=True)

    df = pd.read_csv("data/space_mining_data.csv")
    df_processed = preprocess_features(df)

    feature_cols = joblib.load("models/feature_columns.pkl")
    scaler = joblib.load("models/scaler.pkl")

    profit_model = joblib.load("models/profitability_model.pkl")
    risk_model = joblib.load("models/risk_model.pkl")

    X = df_processed[feature_cols]
    X_scaled = scaler.transform(X)

    profit_pred = profit_model.predict(X_scaled)

    if len(risk_model.classes_) == 1:
        risk_pred = [0] * len(df)
    else:
        risk_pred = risk_model.predict_proba(X_scaled)[:, 1] * 100

    output_df = df.copy()
    output_df["predicted_profitability_billion"] = profit_pred
    output_df["predicted_risk_probability"] = risk_pred

    output_df.to_csv("outputs/profitability_predictions.csv", index=False)

    top_targets = output_df.sort_values("predicted_profitability_billion", ascending=False).head(30)
    top_targets.to_csv("outputs/top_profitable_targets.csv", index=False)

    risk_alerts = output_df[
        (output_df["predicted_risk_probability"] > 75) &
        (output_df["predicted_profitability_billion"] > 20)
    ]
    risk_alerts.to_csv("outputs/risk_alerts.csv", index=False)

    print("✅ Profitability predictions saved in outputs/ folder.")

if __name__ == "__main__":
    predict_profitability()
