"""
generate_data.py
────────────────
Run this ONCE before training to create synthetic training datasets.
Place this file in your project root (same folder as requirements.txt).

Usage:
    python generate_data.py
"""

import os
import numpy as np
import pandas as pd
from pathlib import Path

# ── Create directories if they don't exist ────────────────────────────────────
Path("data/raw").mkdir(parents=True, exist_ok=True)
Path("data/processed").mkdir(parents=True, exist_ok=True)
Path("data/external").mkdir(parents=True, exist_ok=True)
Path("models").mkdir(parents=True, exist_ok=True)
Path("logs").mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(42)

# ── Crop-specific soil & climate signatures ───────────────────────────────────
# Format: crop → (N_mean, P_mean, K_mean, Temp_mean, Humidity_mean, pH_mean, Rainfall_mean)
CROP_PARAMS = {
    "rice":        (90,  45,  43,  24,  82,  6.3, 1800),
    "wheat":       (85,  55,  50,  15,  60,  6.8,  450),
    "maize":       (78,  48,  50,  22,  66,  6.2,  700),
    "chickpea":    (15,  68,  80,  18,  35,  7.2,  160),
    "kidneybeans": (20,  60,  70,  18,  45,  6.4,  350),
    "pigeonpeas":  (18,  55,  60,  28,  55,  6.0,  700),
    "mothbeans":   (20,  48,  48,  32,  30,  7.0,  330),
    "mungbean":    (22,  47,  47,  28,  70,  6.7,  500),
    "blackgram":   (25,  55,  55,  28,  72,  6.6,  650),
    "lentil":      (18,  65,  70,  16,  45,  7.0,  220),
    "pomegranate": (30,  30,  65,  32,  40,  6.3,  500),
    "banana":      (100, 75,  65,  28,  88,  6.1, 1500),
    "mango":       (30,  30,  45,  32,  55,  6.0, 1200),
    "grapes":      (28,  28,  58,  24,  65,  6.0,  600),
    "watermelon":  (75,  70,  70,  33,  78,  6.4,  700),
    "muskmelon":   (65,  65,  65,  32,  75,  6.3,  550),
    "apple":       (25,  30,  55,  12,  78,  5.8,  900),
    "orange":      (30,  30,  55,  25,  70,  6.5, 1000),
    "papaya":      (50,  50,  70,  30,  85,  6.3, 1400),
    "coconut":     (25,  25,  60,  29,  88,  6.5, 1800),
    "cotton":      (90,  55,  45,  32,  65,  6.8,  700),
    "jute":        (85,  50,  40,  32,  85,  6.6, 1700),
    "coffee":      (88,  50,  48,  22,  80,  6.3, 2000),
    "sugarcane":   (80,  45,  40,  30,  78,  6.6, 1500),
    "tobacco":     (30,  48,  48,  28,  65,  6.3,  700),
}

# ── 1. Crop Recommendation Dataset ───────────────────────────────────────────
print("Generating crop_recommendation.csv ...")
rows = []
for crop, (N, P, K, T, H, ph, R) in CROP_PARAMS.items():
    for _ in range(120):           # 120 samples per crop × 25 crops = 3000 rows
        rows.append({
            "N":           round(max(0,   rng.normal(N,  N  * 0.12)), 2),
            "P":           round(max(0,   rng.normal(P,  P  * 0.12)), 2),
            "K":           round(max(0,   rng.normal(K,  K  * 0.12)), 2),
            "temperature": round(max(5,   rng.normal(T,  2.5)),       2),
            "humidity":    round(min(100, max(10, rng.normal(H, 5))), 2),
            "ph":          round(min(9.5, max(3.5, rng.normal(ph, 0.3))), 2),
            "rainfall":    round(max(20,  rng.normal(R,  R  * 0.15)), 2),
            "label":       crop,
        })

df_crop = pd.DataFrame(rows)
df_crop.to_csv("data/raw/crop_recommendation.csv", index=False)
print(f"  ✓ {len(df_crop)} rows  |  {df_crop['label'].nunique()} crops  →  data/raw/crop_recommendation.csv")


# ── 2. Crop Yield Dataset ─────────────────────────────────────────────────────
print("Generating crop_yield.csv ...")

STATES = [
    "Karnataka", "Maharashtra", "Punjab", "Uttar Pradesh", "West Bengal",
    "Andhra Pradesh", "Rajasthan", "Gujarat", "Tamil Nadu", "Madhya Pradesh",
]
SEASONS = ["Kharif", "Rabi", "Whole Year"]
BASE_YIELD = {          # approximate kg / hectare
    "rice": 2500, "wheat": 3000, "maize": 2200, "sugarcane": 7000,
    "cotton": 500, "banana": 5000, "mango": 2000, "coffee": 800,
    "jute": 1200, "coconut": 3000,
}

yield_rows = []
for _ in range(4000):
    crop   = rng.choice(list(CROP_PARAMS.keys()))
    state  = rng.choice(STATES)
    year   = int(rng.integers(1995, 2024))
    area   = round(float(rng.uniform(0.5, 2000)), 2)
    base   = BASE_YIELD.get(crop, 2000)
    trend  = 1 + (year - 1995) * 0.008   # 0.8 % annual productivity gain
    noise  = rng.normal(1.0, 0.12)
    yield_kg_ha = max(100, base * trend * noise)

    yield_rows.append({
        "State_Name":    state,
        "District_Name": f"District_{rng.integers(1, 20)}",
        "Crop_Year":     year,
        "Season":        rng.choice(SEASONS),
        "Crop":          crop,
        "Area":          area,
        "Production":    round(area * yield_kg_ha / 1000, 3),   # in tonnes
    })

df_yield = pd.DataFrame(yield_rows)
df_yield.to_csv("data/raw/crop_yield.csv", index=False)
print(f"  ✓ {len(df_yield)} rows  →  data/raw/crop_yield.csv")


# ── 3. Government Schemes JSON ────────────────────────────────────────────────
print("Generating govt_schemes.json ...")
import json

schemes = [
    {
        "name": "PM-KISAN",
        "full_name": "Pradhan Mantri Kisan Samman Nidhi",
        "benefit": "₹6,000/year direct income support in 3 equal instalments",
        "eligibility": "Small & marginal farmers with cultivable land",
        "website": "https://pmkisan.gov.in",
    },
    {
        "name": "PMFBY",
        "full_name": "Pradhan Mantri Fasal Bima Yojana",
        "benefit": "Crop insurance at 2% premium for Kharif, 1.5% for Rabi",
        "eligibility": "All farmers growing notified crops",
        "website": "https://pmfby.gov.in",
    },
    {
        "name": "KCC",
        "full_name": "Kisan Credit Card",
        "benefit": "Short-term credit up to ₹3 lakh at 4% interest p.a.",
        "eligibility": "Farmers, tenant farmers, sharecroppers",
        "website": "https://www.nabard.org",
    },
    {
        "name": "eNAM",
        "full_name": "National Agriculture Market",
        "benefit": "Online trading platform to get best mandi prices",
        "eligibility": "All farmers",
        "website": "https://www.enam.gov.in",
    },
    {
        "name": "PKVY",
        "full_name": "Paramparagat Krishi Vikas Yojana",
        "benefit": "₹50,000/ha over 3 years for organic farming clusters",
        "eligibility": "Farmer groups adopting organic farming",
        "website": "https://pgsindia-ncof.gov.in",
    },
]

with open("data/external/govt_schemes.json", "w") as f:
    json.dump(schemes, f, indent=2)
print("  ✓ 5 schemes  →  data/external/govt_schemes.json")

print()
print("=" * 55)
print("  All data generated successfully!")
print("  Next step:  python src/models/train_model.py")
print("=" * 55)
