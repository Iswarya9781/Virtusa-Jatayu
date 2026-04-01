import requests
import json

OVERPASS_URL = "https://overpass-api.de/api/interpreter"

# BROAD QUERY: Captures all types of infrastructure used for network in TN
query = """
[out:json][timeout:600];
area["name"="Tamil Nadu"]["boundary"="administrative"]->.searchArea;
(
  // 1. All towers and masts (Communication, Microwave, Radio)
  node["man_made"~"tower|mast"](area.searchArea);
  
  // 2. All dedicated telecom nodes
  node["telecom"](area.searchArea);
  
  // 3. Power infrastructure (These carry rural fiber backhaul)
  node["power"="tower"](area.searchArea);
  
  // 4. Utility nodes often used for rural antennas
  node["tower:type"~"communication|microwave|radio|telecom"](area.searchArea);
);
out body;
"""

print("Downloading Tamil Nadu Infrastructure Grid... (This will take 1-2 minutes)")

try:
    # Use a session for better connection handling
    session = requests.Session()
    response = session.post(OVERPASS_URL, data={'data': query}, timeout=600)
    response.raise_for_status()
    data = response.json()

    towers = []
    for element in data.get("elements", []):
        towers.append({
            "id": element.get("id"),
            "lat": element.get("lat"),
            "lon": element.get("lon"),
            "type": element.get("tags", {}).get("man_made", "utility"),
            "name": element.get("tags", {}).get("name", "Unknown Node")
        })

    # Saving to JSON
    filename = "tn_full_infrastructure_grid.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(towers, f, indent=4)

    print("-" * 30)
    print(f"✅ Success! Data Captured for all of Tamil Nadu.")
    print(f"📊 Total Nodes Found: {len(towers)}")
    print(f"📁 Saved to: {filename}")
    print("-" * 30)

except requests.exceptions.HTTPError as err:
    print(f"HTTP Error: {err}")
except Exception as e:
    print(f"Error: {e}")