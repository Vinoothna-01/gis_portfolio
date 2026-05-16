# 🗺️ U.S. City Population Explorer — GIS Portfolio Project

An interactive GIS web map built with **Python** and **Folium** that visualizes U.S. city population data through circle markers, clustering, and heatmap layers.

---

## 📸 Features

- 🔵 **Interactive Circle Markers** — sized and color-coded by population category
- 🔥 **Population Heatmap Layer** — visualize density across the U.S.
- 📍 **Marker Clustering** — auto-groups nearby cities at lower zoom levels
- 🪟 **Popup Info Cards** — click any city to see population, category & coordinates
- 🗂️ **Layer Control** — toggle between markers and heatmap
- 📊 **Summary Statistics** — printed in terminal on run

---

## 🛠️ Tools & Libraries

| Tool | Purpose |
|------|---------|
| Python 3.x | Core language |
| Folium | Interactive Leaflet.js maps |
| Pandas | Data wrangling & feature engineering |
| GeoPandas | Spatial data support |

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/gis-portfolio.git
cd gis-portfolio
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the script
```bash
python gis_analysis.py
```

### 4. Open the map
```bash
open outputs/us_city_population_map.html
```
Or just double-click the HTML file in your file explorer.

---

## 📁 Project Structure

```
gis-portfolio/
├── gis_analysis.py              # Main analysis & map generation script
├── requirements.txt             # Python dependencies
├── outputs/
│   └── us_city_population_map.html  # Generated interactive map
└── README.md
```

---

## 📊 Dataset

Built-in dataset of **25 major U.S. cities** with:
- City name & state
- Population (U.S. Census estimates)
- Latitude & longitude coordinates
- Derived: population category, size classification

| Category | Population Range | Count |
|----------|-----------------|-------|
| Small | < 500K | 3 |
| Medium | 500K – 1M | 12 |
| Large | 1M – 2M | 6 |
| Major | 2M+ | 4 |

---

## 🔮 Future Improvements

- [ ] Pull live data from U.S. Census Bureau API
- [ ] Add choropleth layer using state-level GeoJSON
- [ ] Integrate AI clustering (K-Means) to group cities by geography + population
- [ ] Add time-series slider for population growth over decades
- [ ] Deploy as a web app using Streamlit

---

## 👤 Author

**[Your Name]**  
[Your GitHub Profile](https://github.com/YOUR_USERNAME)  
[Your LinkedIn](https://linkedin.com/in/YOUR_USERNAME)

---

## 📄 License

MIT License — free to use and modify.
