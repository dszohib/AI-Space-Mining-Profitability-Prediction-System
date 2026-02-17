import os
import random
import numpy as np
import pandas as pd

def generate_space_mining_dataset(output_path="data/space_mining_data.csv", n_rows=2500):
    os.makedirs("data", exist_ok=True)

    asteroid_types = ["C-Type", "S-Type", "M-Type", "P-Type", "D-Type"]
    mission_types = ["Robotic", "Hybrid", "Human-Assisted"]
    launch_sites = ["USA", "Europe", "China", "India", "UAE", "Russia"]

    data = []

    for i in range(n_rows):
        asteroid_type = random.choice(asteroid_types)
        mission_type = random.choice(mission_types)
        launch_site = random.choice(launch_sites)

        distance_million_km = round(random.uniform(5, 500), 2)
        asteroid_diameter_km = round(random.uniform(0.2, 50), 3)
        ore_density = round(random.uniform(0.5, 10), 2)

        rare_earth_percent = round(random.uniform(0.01, 12), 3)
        platinum_percent = round(random.uniform(0.001, 5), 4)
        lithium_percent = round(random.uniform(0.01, 10), 3)
        water_ice_percent = round(random.uniform(0, 30), 2)

        gravity_level = round(random.uniform(0.001, 0.25), 4)
        solar_radiation_risk = round(random.uniform(0, 100), 2)

        fuel_cost_billion = round(distance_million_km * random.uniform(0.005, 0.03), 2)
        mining_cost_billion = round(asteroid_diameter_km * random.uniform(0.02, 0.12), 2)
        security_cost_billion = round(random.uniform(0.1, 2.5), 2)

        tech_readiness = round(random.uniform(1, 10), 2)
        legal_risk_score = round(random.uniform(0, 100), 2)

        # Market prices simulation (per ton)
        rare_earth_price = random.uniform(15000, 80000)
        platinum_price = random.uniform(25000, 60000)
        lithium_price = random.uniform(8000, 30000)

        estimated_mass_million_tons = round((asteroid_diameter_km ** 3) * ore_density * random.uniform(0.1, 2), 2)

        # Estimated revenue calculation (simplified)
        estimated_revenue = (
            estimated_mass_million_tons * 1e6 *
            (
                (rare_earth_percent / 100) * rare_earth_price +
                (platinum_percent / 100) * platinum_price +
                (lithium_percent / 100) * lithium_price
            )
        ) / 1e9  # Convert to billions

        # Total cost
        total_cost = fuel_cost_billion + mining_cost_billion + security_cost_billion

        # Profitability Score
        profitability = estimated_revenue - total_cost

        # Add noise
        profitability += np.random.normal(0, 5)

        # Risk probability simulation
        risk_probability = (
            (distance_million_km / 500) * 40 +
            (solar_radiation_risk / 100) * 30 +
            (legal_risk_score / 100) * 20 -
            (tech_readiness / 10) * 20
        )

        risk_probability = max(0, min(100, risk_probability))

        data.append({
            "target_id": i + 1,
            "asteroid_type": asteroid_type,
            "mission_type": mission_type,
            "launch_site": launch_site,
            "distance_million_km": distance_million_km,
            "asteroid_diameter_km": asteroid_diameter_km,
            "ore_density": ore_density,
            "rare_earth_percent": rare_earth_percent,
            "platinum_percent": platinum_percent,
            "lithium_percent": lithium_percent,
            "water_ice_percent": water_ice_percent,
            "gravity_level": gravity_level,
            "solar_radiation_risk": solar_radiation_risk,
            "fuel_cost_billion": fuel_cost_billion,
            "mining_cost_billion": mining_cost_billion,
            "security_cost_billion": security_cost_billion,
            "tech_readiness": tech_readiness,
            "legal_risk_score": legal_risk_score,
            "estimated_mass_million_tons": estimated_mass_million_tons,
            "estimated_revenue_billion": round(estimated_revenue, 2),
            "total_cost_billion": round(total_cost, 2),
            "profitability_billion": round(profitability, 2),
            "risk_probability": round(risk_probability, 2)
        })

    df = pd.DataFrame(data)
    df.to_csv(output_path, index=False)

    print(f"✅ Dataset created successfully: {output_path}")
    print("Rows:", len(df))

if __name__ == "__main__":
    generate_space_mining_dataset()
