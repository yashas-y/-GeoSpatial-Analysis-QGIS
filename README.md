# Urban Geospatial Analysis — QGIS

A complete geospatial analysis project built with **QGIS 3.x** and **Python**, focused on urban environmental risk assessment and infrastructure planning for a study area in Midtown Manhattan, NYC.

## Objective

Evaluate urban zones for environmental risk by combining flood exposure, air quality sensor data, vegetation coverage (NDVI), population density, and proximity to emergency services — producing a composite risk index to inform urban planning decisions.

## Analyses Performed

| Analysis | Method | Purpose |
|----------|--------|---------|
| **Buffer Analysis** | 500m buffers around critical infrastructure | Identify service coverage gaps |
| **Spatial Join** | Point-in-polygon (POIs per zone) | Measure facility density across zones |
| **Heatmap (KDE)** | Kernel density estimation on AQI readings | Visualize air pollution hotspots |
| **Nearest Facility** | Ellipsoidal distance from zone centroids | Measure emergency response accessibility |
| **Risk Scoring** | Composite weighted index | Rank zones by environmental vulnerability |

### Risk Score Formula

```
Risk = (PopDensity / 10000) × 2 + FloodScore + NDVIPenalty + WarningCount × 1.5
```

Where:
- **FloodScore**: high=3, medium=2, low=1
- **NDVIPenalty**: 2 if NDVI < 0.2 (low vegetation), else 0
- **WarningCount**: sensors in "warning" state within the zone

## Data Layers

| Layer | Type | Features | Key Attributes |
|-------|------|----------|----------------|
| `analysis_zones` | Polygon | 5 zones | population, area, flood_risk, ndvi_index |
| `points_of_interest` | Point | 10 POIs | category, capacity, risk_score |
| `transport_network` | LineString | 6 roads | road_type, lanes, traffic_volume |
| `environmental_sensors` | Point | 8 sensors | type, aqi, pm25, temperature, status |

All data is in **EPSG:4326 (WGS 84)** and stored as GeoJSON.

## Project Structure

```
├── data/                          # Source GeoJSON datasets
│   ├── points_of_interest.geojson
│   ├── zones.geojson
│   ├── transport_network.geojson
│   └── environmental_sensors.geojson
├── scripts/
│   ├── load_project.py            # Load layers + apply categorized/graduated styling
│   ├── spatial_analysis.py        # Full analysis pipeline (5 modules)
│   └── export_results.py          # Export to Shapefile, GeoJSON, CSV
├── styles/                        # QML style definitions
│   ├── zones_flood_risk.qml       # Categorized fill by flood risk
│   ├── poi_categories.qml         # Categorized markers by facility type
│   └── sensor_aqi.qml             # Graduated markers by AQI level
└── output/                        # Generated outputs (gitignored)
```

## Getting Started

### Prerequisites

- [QGIS 3.x](https://qgis.org/en/site/forusers/download.html) (tested on 3.34+)
- No additional plugins required — uses built-in Processing and PyQGIS

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/YashChavanWeb/GeoSpatial-Analysis-QGIS.git
   ```

2. **Open QGIS** and launch the Python Console (`Plugins > Python Console`)

3. **Load all layers with styling**
   ```python
   exec(open(r'path/to/GeoSpatial-Analysis-QGIS/scripts/load_project.py').read())
   ```

4. **Run the analysis pipeline**
   ```python
   exec(open(r'path/to/GeoSpatial-Analysis-QGIS/scripts/spatial_analysis.py').read())
   run_all()
   ```

5. **Export results** (optional)
   ```python
   exec(open(r'path/to/GeoSpatial-Analysis-QGIS/scripts/export_results.py').read())
   export_all_layers()
   ```

## Key Findings (Sample Output)

**Risk Scores by Zone:**

| Zone | Pop Density | Flood | NDVI | Risk Score |
|------|-------------|-------|------|------------|
| Industrial South | 1,154/km² | High | 0.08 | **5.23** |
| Downtown Core | 6,333/km² | High | 0.15 | **6.27** |
| Riverside District | 6,889/km² | High | 0.35 | **4.38** |
| Midtown East | 7,226/km² | Medium | 0.22 | **3.45** |
| Green Belt | 483/km² | Low | 0.72 | **1.10** |

Downtown Core and Industrial South show the highest environmental risk due to a combination of high flood exposure, low vegetation cover, and elevated air pollution readings.

## Tools & Technologies

- **QGIS 3.34** — Desktop GIS platform
- **PyQGIS** — Python bindings for QGIS (layer management, rendering, spatial operations)
- **QGIS Processing Framework** — Buffer, spatial join, kernel density estimation
- **GeoJSON** — Lightweight geospatial data interchange format
- **QML** — QGIS style definition format

## License

MIT
