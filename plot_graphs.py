import os
import pandas as pd
import matplotlib.pyplot as plt

def plot_graphs():
    os.makedirs("outputs", exist_ok=True)

    df = pd.read_csv("outputs/profitability_predictions.csv")

    plt.figure(figsize=(10, 6))
    plt.hist(df["predicted_profitability_billion"], bins=30)
    plt.title("Predicted Profitability Distribution (Billions)")
    plt.xlabel("Profitability (Billion USD)")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(os.path.abspath("outputs/profitability_distribution.png"))
    plt.close()

    plt.figure(figsize=(10, 6))
    plt.scatter(df["predicted_risk_probability"], df["predicted_profitability_billion"], alpha=0.6)
    plt.title("Risk vs Profitability (Space Mining Targets)")
    plt.xlabel("Predicted Risk Probability (%)")
    plt.ylabel("Predicted Profitability (Billion USD)")
    plt.tight_layout()
    plt.savefig(os.path.abspath("outputs/risk_vs_profitability.png"))
    plt.close()

    print("✅ Graphs saved successfully in outputs/ folder.")

if __name__ == "__main__":
    plot_graphs()
