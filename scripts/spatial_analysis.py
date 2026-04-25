"""
QGIS Processing Script: Urban Spatial Analysis Toolkit
Run inside QGIS Python Console or as a Processing script.

Analyses included:
  1. Buffer analysis around critical infrastructure
  2. Point-in-polygon spatial join (POIs per zone)
  3. Heatmap / kernel density estimation
  4. Nearest-facility calculation
  5. Environmental risk scoring
"""

from qgis.core import (
    QgsProject,
    QgsVectorLayer,
    QgsField,
    QgsFeature,
    QgsGeometry,
    QgsPointXY,
    QgsDistanceArea,
    QgsCoordinateReferenceSystem,
    QgsCoordinateTransformContext,
    QgsSpatialIndex,
    QgsGraduatedSymbolRenderer,
    QgsRendererRange,
    QgsSymbol,
    QgsMarkerSymbol,
    QgsFillSymbol,
)
from qgis.analysis import QgsNativeAlgorithms
from qgis.PyQt.QtCore import QVariant
import processing


# ---------------------------------------------------------------------------
# 1. Buffer Analysis — create safety perimeters around infrastructure
# ---------------------------------------------------------------------------
def buffer_critical_infrastructure(layer_name="points_of_interest", distance_m=500):
    """Create buffer zones around infrastructure POIs."""
    layer = QgsProject.instance().mapLayersByName(layer_name)
    if not layer:
        print(f"[ERROR] Layer '{layer_name}' not found.")
        return None
    layer = layer[0]

    result = processing.run("native:buffer", {
        "INPUT": layer,
        "DISTANCE": distance_m,
        "SEGMENTS": 36,
        "END_CAP_STYLE": 0,
        "JOIN_STYLE": 0,
        "MITER_LIMIT": 2,
        "DISSOLVE": False,
        "OUTPUT": "memory:",
    })

    buf_layer = result["OUTPUT"]
    buf_layer.setName(f"Buffer_{distance_m}m")
    QgsProject.instance().addMapLayer(buf_layer)
    print(f"[OK] Created {distance_m}m buffer with {buf_layer.featureCount()} features.")
    return buf_layer


# ---------------------------------------------------------------------------
# 2. Spatial Join — count POIs inside each zone
# ---------------------------------------------------------------------------
def count_pois_per_zone(zone_layer_name="analysis_zones",
                        poi_layer_name="points_of_interest"):
    """Count how many POIs fall inside each analysis zone."""
    zones = QgsProject.instance().mapLayersByName(zone_layer_name)
    pois = QgsProject.instance().mapLayersByName(poi_layer_name)
    if not zones or not pois:
        print("[ERROR] Required layers not found.")
        return None
    zones, pois = zones[0], pois[0]

    result = processing.run("native:countpointsinpolygon", {
        "POLYGONS": zones,
        "POINTS": pois,
        "FIELD": "poi_count",
        "OUTPUT": "memory:",
    })

    out = result["OUTPUT"]
    out.setName("Zones_POI_Count")
    QgsProject.instance().addMapLayer(out)
    print("[OK] Spatial join complete — poi_count field added.")
    return out


# ---------------------------------------------------------------------------
# 3. Kernel Density Estimation (Heatmap)
# ---------------------------------------------------------------------------
def generate_heatmap(layer_name="environmental_sensors",
                     weight_field="aqi",
                     radius=0.005,
                     pixel_size=0.0005):
    """Generate a heatmap raster from sensor readings."""
    layer = QgsProject.instance().mapLayersByName(layer_name)
    if not layer:
        print(f"[ERROR] Layer '{layer_name}' not found.")
        return None
    layer = layer[0]

    result = processing.run("qgis:heatmapkerneldensityestimation", {
        "INPUT": layer,
        "RADIUS": radius,
        "PIXEL_SIZE": pixel_size,
        "WEIGHT_FIELD": weight_field,
        "KERNEL": 0,  # Quartic
        "OUTPUT": "TEMPORARY_OUTPUT",
    })

    print(f"[OK] Heatmap generated: {result['OUTPUT']}")
    return result["OUTPUT"]


# ---------------------------------------------------------------------------
# 4. Nearest Facility — find closest emergency service for each zone centroid
# ---------------------------------------------------------------------------
def nearest_facility(zone_layer_name="analysis_zones",
                     facility_layer_name="points_of_interest",
                     facility_category="emergency"):
    """Calculate distance from each zone centroid to the nearest emergency facility."""
    zones = QgsProject.instance().mapLayersByName(zone_layer_name)
    pois = QgsProject.instance().mapLayersByName(facility_layer_name)
    if not zones or not pois:
        print("[ERROR] Required layers not found.")
        return

    zones, pois = zones[0], pois[0]
    distance_calc = QgsDistanceArea()
    distance_calc.setSourceCrs(
        QgsCoordinateReferenceSystem("EPSG:4326"),
        QgsCoordinateTransformContext(),
    )
    distance_calc.setEllipsoid("WGS84")

    # Filter emergency facilities
    emergency_points = []
    for feat in pois.getFeatures():
        if feat["category"] == facility_category:
            emergency_points.append(feat.geometry().asPoint())

    print(f"{'Zone':<25} {'Nearest Facility (m)':>20}")
    print("-" * 47)
    for zone in zones.getFeatures():
        centroid = zone.geometry().centroid().asPoint()
        min_dist = float("inf")
        for pt in emergency_points:
            d = distance_calc.measureLine(
                QgsPointXY(centroid), QgsPointXY(pt)
            )
            min_dist = min(min_dist, d)
        print(f"{zone['name']:<25} {min_dist:>18.1f} m")


# ---------------------------------------------------------------------------
# 5. Environmental Risk Score — composite index per zone
# ---------------------------------------------------------------------------
def compute_risk_scores(zone_layer_name="analysis_zones",
                        sensor_layer_name="environmental_sensors"):
    """Compute a composite environmental risk score for each zone."""
    zones = QgsProject.instance().mapLayersByName(zone_layer_name)
    sensors = QgsProject.instance().mapLayersByName(sensor_layer_name)
    if not zones or not sensors:
        print("[ERROR] Required layers not found.")
        return

    zones, sensors = zones[0], sensors[0]

    flood_weight = {"high": 3, "medium": 2, "low": 1}
    ndvi_penalty_threshold = 0.2

    print(f"\n{'Zone':<22} {'Pop Density':>12} {'Flood':>7} {'NDVI':>6} {'Risk':>7}")
    print("-" * 58)

    for zone in zones.getFeatures():
        pop_density = zone["population"] / zone["area_sqkm"]
        flood_score = flood_weight.get(zone["flood_risk"], 1)
        ndvi = zone["ndvi_index"]
        ndvi_score = 2 if ndvi < ndvi_penalty_threshold else 0

        # Count sensors in warning state inside zone
        warning_count = 0
        zone_geom = zone.geometry()
        for sensor in sensors.getFeatures():
            if zone_geom.contains(sensor.geometry()):
                if sensor["status"] == "warning":
                    warning_count += 1

        # Composite: normalized population density + flood + vegetation + warnings
        risk = (pop_density / 10000) * 2 + flood_score + ndvi_score + warning_count * 1.5
        print(f"{zone['name']:<22} {pop_density:>10.0f}/km² {flood_score:>5} {ndvi:>6.2f} {risk:>7.2f}")

    sensors.getFeatures()  # reset iterator


# ---------------------------------------------------------------------------
# Runner — call from QGIS Python Console
# ---------------------------------------------------------------------------
def run_all():
    """Execute the full analysis pipeline."""
    print("=" * 60)
    print("  URBAN GEOSPATIAL ANALYSIS — FULL PIPELINE")
    print("=" * 60)

    print("\n>>> Step 1: Buffer Analysis (500 m)")
    buffer_critical_infrastructure(distance_m=500)

    print("\n>>> Step 2: POIs per Zone (Spatial Join)")
    count_pois_per_zone()

    print("\n>>> Step 3: AQI Heatmap")
    generate_heatmap()

    print("\n>>> Step 4: Nearest Emergency Facility")
    nearest_facility()

    print("\n>>> Step 5: Environmental Risk Scores")
    compute_risk_scores()

    print("\n" + "=" * 60)
    print("  ANALYSIS COMPLETE")
    print("=" * 60)


if __name__ == "__console__":
    run_all()
