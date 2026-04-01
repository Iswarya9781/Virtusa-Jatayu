import requests
import json

OVERPASS_URL = "https://overpass-api.de/api/interpreter"

# 1. PRIMARY: Towers (High Level)
tower_query = """
[out:json][timeout:300];
area["name"="Tamil Nadu"]["boundary"="administrative"]->.searchArea;
(node["man_made"~"tower|mast"](area.searchArea););
out body;
"""

# 2. SECONDARY: Connectors (Street Level)
# Including Splitters, Distribution Points, and Utility Poles used for Telecom
connector_query = """
[out:json][timeout:600];
area["name"="Tamil Nadu"]["boundary"="administrative"]->.searchArea;
(
  node["telecom"~"distribution_point|connection_point|splitter|street_cabinet"](area.searchArea);
  node["man_made"="utility_pole"]["utility"="telecom"](area.searchArea);
  node["man_made"="street_cabinet"]["utility"="telecom"](area.searchArea);
);
out body;
"""

def fetch_and_save(query, filename):
    print(f"Fetching data for {filename}...")
    try:
        response = requests.post(OVERPASS_URL, data={'data': query}, timeout=600)
        response.raise_for_status()
        data = response.json()
        nodes = []
        for el in data.get("elements", []):
            nodes.append({
                "id": el.get("id"),
                "lat": el.get("lat"),
                "lon": el.get("lon"),
                "tag": el.get("tags", {}).get("telecom", el.get("tags", {}).get("man_made", "connector"))
            })
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(nodes, f, indent=4)
        print(f"✅ Saved {len(nodes)} nodes to {filename}")
    except Exception as e:
        print(f"❌ Error: {e}")

fetch_and_save(tower_query, "towers.json")
fetch_and_save(connector_query, "connectors.json")