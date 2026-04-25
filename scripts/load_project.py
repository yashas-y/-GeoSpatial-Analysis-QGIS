"""
QGIS Startup Script — Load all project layers and apply styling.
Run this in the QGIS Python Console to bootstrap the project.

Usage:
  1. Open QGIS
  2. Open the Python Console  (Plugins > Python Console)
  3. Run:  exec(open('C:/Users/yashc/GeoSpatial-Analysis-QGIS/scripts/load_project.py').read())
"""

import os
from qgis.core import (
    QgsProject,
    QgsVectorLayer,
    QgsMarkerSymbol,
    QgsLineSymbol,
    QgsFillSymbol,
    QgsCategorizedSymbolRenderer,
    QgsRendererCategory,
    QgsGraduatedSymbolRenderer,
    QgsRendererRange,
    QgsClassificationEqualInterval,
    QgsSymbol,
    QgsSingleSymbolRenderer,
    QgsSimpleMarkerSymbolLayer,
    QgsSimpleLineSymbolLayer,
    QgsSimpleFillSymbolLayer,
)
from qgis.PyQt.QtGui import QColor
from qgis.PyQt.QtCore import Qt

PROJECT_DIR = "C:/Users/yashc/GeoSpatial-Analysis-QGIS"
DATA_DIR = os.path.join(PROJECT_DIR, "data")

project = QgsProject.instance()
project.setTitle("Urban Geospatial Analysis")


# ---- Helper ------------------------------------------------------------------
def load_geojson(filename, display_name):
    path = os.path.join(DATA_DIR, filename)
    layer = QgsVectorLayer(path, display_name, "ogr")
    if not layer.isValid():
        print(f"[WARN] Failed to load {filename}")
        return None
    project.addMapLayer(layer)
    print(f"[OK] Loaded: {display_name}  ({layer.featureCount()} features)")
    return layer


# ---- Load Layers -------------------------------------------------------------
zones_layer = load_geojson("zones.geojson", "analysis_zones")
roads_layer = load_geojson("transport_network.geojson", "transport_network")
poi_layer = load_geojson("points_of_interest.geojson", "points_of_interest")
sensor_layer = load_geojson("environmental_sensors.geojson", "environmental_sensors")


# ---- Style: Zones (categorized by flood_risk) --------------------------------
if zones_layer:
    categories = []
    color_map = {
        "high": QColor("#e74c3c"),
        "medium": QColor("#f39c12"),
        "low": QColor("#27ae60"),
    }
    for value, color in color_map.items():
        symbol = QgsFillSymbol.createSimple({
            "color": color.name(),
            "outline_color": "#2c3e50",
            "outline_width": "0.5",
        })
        symbol.setOpacity(0.45)
        categories.append(QgsRendererCategory(value, symbol, value.capitalize()))

    renderer = QgsCategorizedSymbolRenderer("flood_risk", categories)
    zones_layer.setRenderer(renderer)
    zones_layer.triggerRepaint()
    print("[OK] Styled zones by flood risk.")


# ---- Style: Roads (categorized by road_type) ---------------------------------
if roads_layer:
    road_styles = {
        "primary": {"color": "#2c3e50", "width": "1.8"},
        "secondary": {"color": "#7f8c8d", "width": "1.2"},
        "tertiary": {"color": "#bdc3c7", "width": "0.8"},
    }
    categories = []
    for rtype, style in road_styles.items():
        sym = QgsLineSymbol.createSimple(style)
        categories.append(QgsRendererCategory(rtype, sym, rtype.capitalize()))

    renderer = QgsCategorizedSymbolRenderer("road_type", categories)
    roads_layer.setRenderer(renderer)
    roads_layer.triggerRepaint()
    print("[OK] Styled roads by type.")


# ---- Style: POIs (categorized by category) -----------------------------------
if poi_layer:
    poi_colors = {
        "healthcare": "#e74c3c",
        "emergency": "#3498db",
        "education": "#9b59b6",
        "public": "#2ecc71",
        "infrastructure": "#e67e22",
    }
    categories = []
    for cat, color in poi_colors.items():
        sym = QgsMarkerSymbol.createSimple({
            "name": "circle",
            "color": color,
            "size": "4",
            "outline_color": "#2c3e50",
            "outline_width": "0.4",
        })
        categories.append(QgsRendererCategory(cat, sym, cat.capitalize()))

    renderer = QgsCategorizedSymbolRenderer("category", categories)
    poi_layer.setRenderer(renderer)
    poi_layer.triggerRepaint()
    print("[OK] Styled POIs by category.")


# ---- Style: Sensors (graduated by AQI) ---------------------------------------
if sensor_layer:
    ranges = [
        QgsRendererRange(0, 50, QgsMarkerSymbol.createSimple({"name": "triangle", "color": "#27ae60", "size": "5"}), "Good (0-50)"),
        QgsRendererRange(50, 100, QgsMarkerSymbol.createSimple({"name": "triangle", "color": "#f1c40f", "size": "5"}), "Moderate (50-100)"),
        QgsRendererRange(100, 150, QgsMarkerSymbol.createSimple({"name": "triangle", "color": "#e67e22", "size": "5"}), "Unhealthy-Sensitive (100-150)"),
        QgsRendererRange(150, 500, QgsMarkerSymbol.createSimple({"name": "triangle", "color": "#e74c3c", "size": "5"}), "Unhealthy (150+)"),
    ]
    renderer = QgsGraduatedSymbolRenderer("aqi", ranges)
    sensor_layer.setRenderer(renderer)
    sensor_layer.triggerRepaint()
    print("[OK] Styled sensors by AQI level.")


# ---- Zoom to extent ----------------------------------------------------------
canvas = iface.mapCanvas()
canvas.setExtent(zones_layer.extent() if zones_layer else poi_layer.extent())
canvas.refresh()

print("\n=== Project loaded successfully! ===")
print("Next steps:")
print("  - Run spatial_analysis.py  →  exec(open(r'C:/Users/yashc/GeoSpatial-Analysis-QGIS/scripts/spatial_analysis.py').read())")
print("  - Then call run_all() to execute the full analysis pipeline")
