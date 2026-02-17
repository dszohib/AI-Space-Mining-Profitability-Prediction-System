import os

def run_pipeline():
    print("\n🚀 Running AI Space Mining Profitability Prediction System...\n")

    if not os.path.exists("data/space_mining_data.csv"):
        print("⚠️ Dataset not found. Generating dataset...")
        os.system("python generate_dataset.py")

    if not os.path.exists("models/profitability_model.pkl"):
        print("⚠️ Model not found. Training models...")
        os.system("python train_model.py")

    print("✅ Predicting profitability...")
    os.system("python predict_profitability.py")

    print("✅ Plotting graphs...")
    os.system("python plot_graphs.py")

    print("✅ Generating report...")
    os.system("python generate_report.py")

    print("\n🔥 Pipeline Completed Successfully.")
    print("📌 Check outputs/ folder for results.")

if __name__ == "__main__":
    run_pipeline()
