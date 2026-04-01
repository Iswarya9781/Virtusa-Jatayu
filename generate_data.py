import pandas as pd
import random
import os

os.makedirs("data", exist_ok=True)

# Districts with approximate geometric centers for detection logic
# We will use these centers to calculate distance for detection in the app
districts_data = [
    {"name": "Ariyalur", "lat": 11.08, "lon": 79.08},
    {"name": "Chengalpattu", "lat": 12.70, "lon": 79.97},
    {"name": "Chennai", "lat": 13.08, "lon": 80.27},
    {"name": "Coimbatore", "lat": 11.02, "lon": 76.96},
    {"name": "Cuddalore", "lat": 11.75, "lon": 79.50},
    {"name": "Dharmapuri", "lat": 12.13, "lon": 78.17},
    {"name": "Dindigul", "lat": 10.37, "lon": 77.98},
    {"name": "Erode", "lat": 11.34, "lon": 77.72},
    {"name": "Kallakurichi", "lat": 11.52, "lon": 78.97},
    {"name": "Kanchipuram", "lat": 12.83, "lon": 79.70},
    {"name": "Kanyakumari", "lat": 8.09, "lon": 77.54},
    {"name": "Karur", "lat": 10.96, "lon": 78.08},
    {"name": "Krishnagiri", "lat": 12.52, "lon": 78.21},
    {"name": "Madurai", "lat": 9.93, "lon": 78.12},
    {"name": "Mayiladuthurai", "lat": 11.10, "lon": 79.65},
    {"name": "Nagapattinam", "lat": 10.77, "lon": 79.84},
    {"name": "Namakkal", "lat": 11.22, "lon": 78.17},
    {"name": "Nilgiris", "lat": 11.41, "lon": 76.72},
    {"name": "Perambalur", "lat": 11.23, "lon": 78.88},
    {"name": "Pudukkottai", "lat": 10.38, "lon": 78.82},
    {"name": "Ramanathapuram", "lat": 9.37, "lon": 78.84},
    {"name": "Ranipet", "lat": 12.93, "lon": 79.33},
    {"name": "Salem", "lat": 11.66, "lon": 78.14},
    {"name": "Sivaganga", "lat": 9.85, "lon": 78.70},
    {"name": "Tenkasi", "lat": 8.96, "lon": 77.30},
    {"name": "Thanjavur", "lat": 10.79, "lon": 79.13},
    {"name": "Theni", "lat": 10.01, "lon": 77.48},
    {"name": "Thoothukudi", "lat": 8.81, "lon": 78.14},
    {"name": "Tiruchirappalli", "lat": 10.79, "lon": 78.71},
    {"name": "Tirunelveli", "lat": 8.73, "lon": 77.70},
    {"name": "Tirupathur", "lat": 12.50, "lon": 78.58},
    {"name": "Tiruppur", "lat": 11.11, "lon": 77.34},
    {"name": "Tiruvallur", "lat": 13.15, "lon": 79.90},
    {"name": "Tiruvannamalai", "lat": 12.25, "lon": 79.07},
    {"name": "Tiruvarur", "lat": 10.78, "lon": 79.64},
    {"name": "Vellore", "lat": 12.92, "lon": 79.13},
    {"name": "Viluppuram", "lat": 11.93, "lon": 79.48},
    {"name": "Virudhunagar", "lat": 9.58, "lon": 77.97},
    {"name": "General Tamil Nadu", "lat": 0, "lon": 0} # Fallback
]

final_data = []

print("Generating district cost data...")

for d in districts_data:
    name = d['name']
    
    # Cost Factors
    base_fiber = 400
    base_trench = 110
    base_conn = 750
    base_fixed = 25000
    
    # Variation logic (Urban vs Rural vs Hilly)
    factor = 1.0
    if name == "Chennai":
        factor = 1.30
    elif name in ["Coimbatore", "Madurai", "Tiruchirappalli"]:
        factor = 1.15
    elif name in ["Nilgiris", "Kanyakumari"]:
        factor = 1.20
    elif name == "General Tamil Nadu":
        factor = 1.0
    else:
        factor = 0.95 + random.uniform(0, 0.10)

    final_data.append({
        "District": name,
        "FiberCostPerM": round(base_fiber * factor),
        "TrenchingCostPerM": round(base_trench * factor),
        "ConnectorCost": round(base_conn * factor),
        "FixedCost": round(base_fixed * factor),
        "LatCenter": d['lat'],
        "LonCenter": d['lon']
    })

df = pd.DataFrame(final_data)
df.to_csv("data/district_costs.csv", index=False)
print("Generated data/district_costs.csv")