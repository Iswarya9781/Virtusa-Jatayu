# data/fetch_needed.py

import osmnx as ox
import json

OUTPUT_FILE = "data/tamil_nadu_needed.json"

# center location (you can change)
CENTER_POINT = (13.0827, 80.2707)  # Chennai

# radius in meters (increase for more coverage)
DIST = 5000


def build_graph(G):
    graph = {}

    for u, v, data in G.edges(data=True):

        lat1 = G.nodes[u]["y"]
        lon1 = G.nodes[u]["x"]

        lat2 = G.nodes[v]["y"]
        lon2 = G.nodes[v]["x"]

        k1 = f"{lat1},{lon1}"
        k2 = f"{lat2},{lon2}"

        graph.setdefault(k1, []).append(k2)
        graph.setdefault(k2, []).append(k1)

    return graph


def extract_towers(center_point, dist):

    print("Fetching towers...")

    tags = {
        "man_made": ["tower", "mast"],
        "power": ["tower", "pole"]
    }

    gdf = ox.features_from_point(
        center_point,
        tags=tags,
        dist=dist
    )

    towers = []

    for _, row in gdf.iterrows():
        try:
            if row.geometry.geom_type == "Point":
                towers.append({
                    "lat": float(row.geometry.y),
                    "lon": float(row.geometry.x)
                })
        except:
            continue

    return towers


def main():

    print("Downloading road network...")

    G = ox.graph_from_point(
        CENTER_POINT,
        dist=DIST,
        network_type="drive"
    )

    print("Building graph...")

    graph = build_graph(G)

    towers = extract_towers(CENTER_POINT, DIST)

    print("Saving JSON...")

    output = {
        "graph": graph,
        "towers": towers
    }

    with open(OUTPUT_FILE, "w") as f:
        json.dump(output, f)

    print("DONE ✅")
    print(f"Graph nodes: {len(graph)}")
    print(f"Towers found: {len(towers)}")


if __name__ == "__main__":
    main()