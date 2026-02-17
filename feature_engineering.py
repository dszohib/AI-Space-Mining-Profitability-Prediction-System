import pandas as pd

def preprocess_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df = pd.get_dummies(df, columns=["asteroid_type", "mission_type", "launch_site"], drop_first=True)

    df["resource_quality_index"] = (
        df["rare_earth_percent"] * 3 +
        df["platinum_percent"] * 5 +
        df["lithium_percent"] * 2 +
        df["water_ice_percent"] * 1
    )

    df["mission_difficulty_index"] = (
        df["distance_million_km"] * 0.1 +
        df["solar_radiation_risk"] * 0.3 +
        df["gravity_level"] * 200
    )

    df["investment_load_index"] = df["fuel_cost_billion"] + df["mining_cost_billion"] + df["security_cost_billion"]

    return df
