"""
Export analysis results to various formats.
Run inside QGIS Python Console after running the analysis.
"""

import os
from qgis.core import (
    QgsProject,
    QgsVectorFileWriter,
    QgsCoordinateReferenceSystem,
    QgsCoordinateTransformContext,
    QgsLayoutExporter,
    QgsRectangle,
)

OUTPUT_DIR = "C:/Users/yashc/GeoSpatial-Analysis-QGIS/output"


def export_layer_to_shapefile(layer_name, filename=None):
    """Export a vector layer to Shapefile."""
    layer = QgsProject.instance().mapLayersByName(layer_name)
    if not layer:
        print(f"[ERROR] Layer '{layer_name}' not found.")
        return
    layer = layer[0]
    fname = filename or layer_name.replace(" ", "_")
    out_path = os.path.join(OUTPUT_DIR, f"{fname}.shp")

    options = QgsVectorFileWriter.SaveVectorOptions()
    options.driverName = "ESRI Shapefile"
    error = QgsVectorFileWriter.writeAsVectorFormatV3(
        layer, out_path, QgsCoordinateTransformContext(), options
    )
    if error[0] == QgsVectorFileWriter.NoError:
        print(f"[OK] Exported: {out_path}")
    else:
        print(f"[ERROR] Export failed: {error}")


def export_layer_to_geojson(layer_name, filename=None):
    """Export a vector layer to GeoJSON."""
    layer = QgsProject.instance().mapLayersByName(layer_name)
    if not layer:
        print(f"[ERROR] Layer '{layer_name}' not found.")
        return
    layer = layer[0]
    fname = filename or layer_name.replace(" ", "_")
    out_path = os.path.join(OUTPUT_DIR, f"{fname}.geojson")

    options = QgsVectorFileWriter.SaveVectorOptions()
    options.driverName = "GeoJSON"
    error = QgsVectorFileWriter.writeAsVectorFormatV3(
        layer, out_path, QgsCoordinateTransformContext(), options
    )
    if error[0] == QgsVectorFileWriter.NoError:
        print(f"[OK] Exported: {out_path}")
    else:
        print(f"[ERROR] Export failed: {error}")


def export_layer_to_csv(layer_name, filename=None):
    """Export a vector layer attribute table to CSV."""
    layer = QgsProject.instance().mapLayersByName(layer_name)
    if not layer:
        print(f"[ERROR] Layer '{layer_name}' not found.")
        return
    layer = layer[0]
    fname = filename or layer_name.replace(" ", "_")
    out_path = os.path.join(OUTPUT_DIR, f"{fname}.csv")

    options = QgsVectorFileWriter.SaveVectorOptions()
    options.driverName = "CSV"
    options.layerOptions = ["GEOMETRY=AS_WKT"]
    error = QgsVectorFileWriter.writeAsVectorFormatV3(
        layer, out_path, QgsCoordinateTransformContext(), options
    )
    if error[0] == QgsVectorFileWriter.NoError:
        print(f"[OK] Exported: {out_path}")
    else:
        print(f"[ERROR] Export failed: {error}")


def export_all_layers():
    """Export all project layers in multiple formats."""
    print("=" * 50)
    print("  EXPORTING ALL LAYERS")
    print("=" * 50)
    for layer in QgsProject.instance().mapLayers().values():
        name = layer.name()
        print(f"\n--- {name} ---")
        export_layer_to_geojson(name)
        export_layer_to_csv(name)
    print("\n[DONE] All exports saved to:", OUTPUT_DIR)


if __name__ == "__console__":
    export_all_layers()
