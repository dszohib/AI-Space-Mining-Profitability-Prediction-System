import os
import pandas as pd

def generate_report():
    os.makedirs("outputs", exist_ok=True)

    df = pd.read_csv("outputs/profitability_predictions.csv")

    avg_profit = df["predicted_profitability_billion"].mean()
    max_profit = df["predicted_profitability_billion"].max()
    avg_risk = df["predicted_risk_probability"].mean()

    top_target = df.sort_values("predicted_profitability_billion", ascending=False).head(1)

    report_lines = []
    report_lines.append("AI SPACE MINING PROFITABILITY REPORT")
    report_lines.append("=" * 70)
    report_lines.append(f"Total Targets Analyzed: {len(df)}")
    report_lines.append(f"Average Predicted Profitability: {avg_profit:.2f} Billion USD")
    report_lines.append(f"Maximum Predicted Profitability: {max_profit:.2f} Billion USD")
    report_lines.append(f"Average Predicted Risk Probability: {avg_risk:.2f}%")
    report_lines.append("=" * 70)

    report_lines.append("\nTOP PROFITABLE TARGET:")
    report_lines.append(str(top_target.to_string(index=False)))

    high_profit_low_risk = df[
        (df["predicted_profitability_billion"] > 30) &
        (df["predicted_risk_probability"] < 40)
    ]

    report_lines.append("\nBEST INVESTMENT TARGETS (High Profit + Low Risk):")
    if len(high_profit_low_risk) == 0:
        report_lines.append("No targets found in this category.")
    else:
        report_lines.append(high_profit_low_risk.head(10).to_string(index=False))

    report_lines.append("\nAI RECOMMENDATION:")
    if avg_profit > 20 and avg_risk < 50:
        report_lines.append("Overall market shows high profitability potential. Recommend investment expansion.")
    elif avg_profit > 20 and avg_risk >= 50:
        report_lines.append("Profit potential is high but risk is significant. Recommend selective mission planning.")
    else:
        report_lines.append("Profitability is not strong. Recommend technology improvement before major investments.")

    report_path = "outputs/space_mining_report.txt"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))

    print(f"✅ Report generated successfully: {report_path}")

if __name__ == "__main__":
    generate_report()
