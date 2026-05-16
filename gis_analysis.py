"""
GIS Portfolio Project: U.S. City Population & Density Interactive Map
Author: [Your Name]
Tools: Python, Folium, Pandas, GeoPandas
Description: An interactive choropleth and marker map analyzing U.S. city
             population data with spatial filtering and clustering.
"""

import folium
from folium.plugins import MarkerCluster, HeatMap
import pandas as pd
import json
import os

# ── 1. Sample Dataset (U.S. Cities with Population & Coordinates) ─────────────
data = {
    "city": [
        "New York", "Los Angeles", "Chicago", "Houston", "Phoenix",
        "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose",
        "Austin", "Jacksonville", "Fort Worth", "Columbus", "Charlotte",
        "Indianapolis", "San Francisco", "Seattle", "Denver", "Nashville",
        "Atlanta", "Miami", "Minneapolis", "Portland", "Las Vegas"
    ],
    "state": [
        "NY", "CA", "IL", "TX", "AZ",
        "PA", "TX", "CA", "TX", "CA",
        "TX", "FL", "TX", "OH", "NC",
        "IN", "CA", "WA", "CO", "TN",
        "GA", "FL", "MN", "OR", "NV"
    ],
    "population": [
        8336817, 3979576, 2693976, 2304580, 1608139,
        1603797, 1434625, 1386932, 1304379, 1013240,
        978908, 949611, 918915, 905748, 885708,
        887642, 873965, 737255, 715522, 689447,
        498715, 467963, 429954, 652503, 641903
    ],
    "lat": [
        40.7128, 34.0522, 41.8781, 29.7604, 33.4484,
        39.9526, 29.4241, 32.7157, 32.7767, 37.3382,
        30.2672, 30.3322, 32.7555, 39.9612, 35.2271,
        39.7684, 37.7749, 47.6062, 39.7392, 36.1627,
        33.7490, 25.7617, 44.9778, 45.5051, 36.1699
    ],
    "lon": [
        -74.0060, -118.2437, -87.6298, -95.3698, -112.0740,
        -75.1652, -98.4936, -117.1611, -96.7970, -121.8863,
        -97.7431, -81.6557, -97.3308, -82.9988, -80.8431,
        -86.1581, -122.4194, -122.3321, -104.9903, -86.7816,
        -84.3880, -80.1918, -93.2650, -122.6750, -115.1398
    ]
}

df = pd.DataFrame(data)

# ── 2. Feature Engineering ─────────────────────────────────────────────────────
df["population_millions"] = (df["population"] / 1_000_000).round(2)
df["size_category"] = pd.cut(
    df["population"],
    bins=[0, 500_000, 1_000_000, 2_000_000, float("inf")],
    labels=["Small (<500K)", "Medium (500K-1M)", "Large (1M-2M)", "Major (2M+)"]
)

# ── 3. Color Mapping by Size Category ─────────────────────────────────────────
color_map = {
    "Small (<500K)":    "green",
    "Medium (500K-1M)": "blue",
    "Large (1M-2M)":    "orange",
    "Major (2M+)":      "red"
}

# ── 4. Build the Interactive Map ───────────────────────────────────────────────
m = folium.Map(
    location=[39.5, -98.35],
    zoom_start=4,
    tiles="CartoDB positron"
)

# ── 5. Add Title ───────────────────────────────────────────────────────────────
title_html = """
<div style="position: fixed; top: 15px; left: 50%; transform: translateX(-50%);
     z-index: 1000; background: white; padding: 10px 20px;
     border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.3);
     font-family: Arial; font-size: 16px; font-weight: bold; color: #333;">
    🗺️ U.S. City Population Explorer
</div>
"""
m.get_root().html.add_child(folium.Element(title_html))

# ── 6. Marker Cluster Layer ────────────────────────────────────────────────────
cluster = MarkerCluster(name="City Markers").add_to(m)

for _, row in df.iterrows():
    popup_html = f"""
    <div style="font-family: Arial; min-width: 180px;">
        <h4 style="margin:0; color:#2c3e50;">{row['city']}, {row['state']}</h4>
        <hr style="margin:5px 0;">
        <b>Population:</b> {row['population']:,}<br>
        <b>Category:</b> {row['size_category']}<br>
        <b>Coordinates:</b> ({row['lat']:.4f}, {row['lon']:.4f})
    </div>
    """
    folium.CircleMarker(
        location=[row["lat"], row["lon"]],
        radius=max(6, row["population"] / 250_000),
        color=color_map[str(row["size_category"])],
        fill=True,
        fill_color=color_map[str(row["size_category"])],
        fill_opacity=0.7,
        popup=folium.Popup(popup_html, max_width=250),
        tooltip=f"{row['city']} — {row['population_millions']}M people"
    ).add_to(cluster)

# ── 7. Heatmap Layer ───────────────────────────────────────────────────────────
heat_data = [[row["lat"], row["lon"], row["population"]] for _, row in df.iterrows()]
HeatMap(heat_data, name="Population Heatmap", radius=40, blur=25, min_opacity=0.3).add_to(m)

# ── 8. Legend ──────────────────────────────────────────────────────────────────
legend_html = """
<div style="position: fixed; bottom: 30px; left: 30px; z-index: 1000;
     background: white; padding: 12px 16px; border-radius: 8px;
     box-shadow: 0 2px 8px rgba(0,0,0,0.3); font-family: Arial; font-size: 13px;">
    <b>Population Size</b><br>
    <span style="color:green;">●</span> Small (&lt;500K)<br>
    <span style="color:blue;">●</span> Medium (500K–1M)<br>
    <span style="color:orange;">●</span> Large (1M–2M)<br>
    <span style="color:red;">●</span> Major (2M+)
</div>
"""
m.get_root().html.add_child(folium.Element(legend_html))

# ── 9. Layer Control ───────────────────────────────────────────────────────────
folium.LayerControl().add_to(m)

# ── 10. Save Output ────────────────────────────────────────────────────────────
output_path = os.path.join("outputs", "us_city_population_map.html")
m.save(output_path)
print(f"✅ Map saved to: {output_path}")

# ── 11. Summary Statistics ─────────────────────────────────────────────────────
print("\n📊 Dataset Summary:")
print(f"   Total cities analyzed : {len(df)}")
print(f"   Total population      : {df['population'].sum():,}")
print(f"   Largest city          : {df.loc[df['population'].idxmax(), 'city']} ({df['population'].max():,})")
print(f"   Smallest city         : {df.loc[df['population'].idxmin(), 'city']} ({df['population'].min():,})")
print(f"   Average population    : {int(df['population'].mean()):,}")
print("\n📍 Cities by Category:")
print(df.groupby("size_category")["city"].count().to_string())
