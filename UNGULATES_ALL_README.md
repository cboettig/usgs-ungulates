# USGS Ungulate Migration Data - Combined Dataset

## Overview
This dataset combines all ungulate migration data from 5 volumes of USGS data into a single GeoParquet file with standardized metadata and projection.

## File Information
- **Filename**: `usgs_ungulates_all.parquet`
- **Format**: GeoParquet
- **Size**: 439 MB
- **Total Features**: 16,845
- **Projection**: Web Mercator (EPSG:3857)
- **Extent**: Western United States

## Data Summary

### By Species
- **Mule Deer (MuleDeer/MD)**: 10,710 features
- **Elk/ELK**: 3,539 features  
- **Pronghorn (Pronghorn/PR)**: 2,298 features
- **Moose**: 43 features
- **White-tailed Deer**: 4 features

### By Object Type
- **Routes**: 12,048 features (migration routes/paths)
- **WinterRange**: 1,123 features (winter habitat ranges)
- **Corridors**: 718 features (migration corridors)
- **AnnualRange**: 85 features (year-round habitat)
- **Stopovers**: 71 features (stopover sites; includes 'Stopover' and 'StopOver' spelling variants)
- **Migration Routes**: 11 features (polygon migration routes; stored as 'Migration Routes' with a space)
- **Unknown/unassigned**: 2,789 features (object type not populated)

### By State
- Wyoming (WY): 7,347 features
- California (CA): 2,205 features
- Arizona (AZ): 1,426 features
- Washington (WA): 798 features
- Utah (UT): 744 features
- New Mexico (NM): 529 features
- Nevada (NV): 470 features
- California-Nevada (CA_NV): 177 features
- Oregon (OR): 95 features
- Idaho-Nevada (IDNV): 14 features

### By Volume
- Volume 1 (2019): 7,318 features
- Volume 2 (2020): 4,663 features
- Volume 3: 1,870 features
- Volume 4: 1,281 features
- Volume 5: 1,713 features

### By Year
- 2019: 6,696 features
- 2020: 3,107 features
- 2021: 1,556 features
- Unknown: 5,486 features

### Geometry Types
- LineString: 13,266 (routes/paths)
- Polygon: 3,220 (ranges/corridors)
- MultiPolygon: 299 (complex ranges)
- MultiLineString: 59 (complex routes)

## Fields

All original shapefile fields have been preserved and standardized where the same concept had different names across volumes.

| Field | Type | Description | % Populated |
|-------|------|-------------|-------------|
| `species` | String | Species name (Elk, MuleDeer, Pronghorn, Moose, etc.) | 83.4% |
| `state` | String | State or state combination (WY, CA, AZ, IDNV, etc.) | 83.4% |
| `herd` | String | Herd or population name | 83.6% |
| `object_type` | String | Type of feature (Routes, Corridors, WinterRange, etc.) | 83.4% |
| `volume` | Integer | Source volume number (1-5) | 100.0% |
| `source_file` | String | Original shapefile name | 100.0% |
| `data_type` | String | Data type classification from original files | 28.9% |
| `contour` | String | Contour information (e.g., "10", "50") | 1.1% |
| `mig_id` | String | Migration ID from GPS collar data | 58.7% |
| `gridcode` | Real | Grid code value from analysis | 15.6% |
| `feature_id` | String | Original feature ID from source | 53.3% |
| `first_date` | String | First date of observation/tracking | 65.3% |
| `last_date` | String | Last date of observation/tracking | 65.3% |
| `year` | Real | Year of data collection | 47.4% |
| `season` | String | Season (fa=fall, sp=spring, etc.) | 46.4% |
| `layer_num` | Real | Layer number from multi-layer datasets | 0.2% |
| `quantile` | Real | Quantile value for probability surfaces | 0.2% |
| `individual_year` | String | Individual animal ID and year | 16.7% |
| `shape_length` | Real | Length in meters (or miles/MILES converted) | 8.9% |
| `shape_area` | Real | Area in square meters (or acres/sqmiles converted) | 4.1% |
| `level` | String | Use level (Low, High, etc.) | 0.7% |
| `details` | String | Additional details about the feature | 2.3% |
| `geometry` | Geometry | Spatial feature (LineString, Polygon, etc.) | 100.0% |

### Field Standardization

The following original field names were mapped to standardized names:
- **mig_id**: Combines `mig` and `AID` fields
- **feature_id**: Combines `id`, `ID`, and `OBJECTID` fields  
- **first_date**: Combines `firstdate` and `FirstDate` fields
- **last_date**: Combines `lastdate` and `LastDate` fields
- **year**: Combines `year` and `Year` fields
- **season**: Combines `season` and `Season` fields
- **shape_length**: Combines `Shape_Leng`, `MILES`, and `Miles` fields
- **shape_area**: Combines `Shape_Area`, `SqMiles`, and `Acres` fields
- **level**: Combines `Level` and `Use` fields
- **herd**: Combines `Herd`, `HERDNAME`, and `Name` fields

## Processing Notes

- All data transformed from source projection (NAD83 Albers EPSG:5072 or WGS84) to Web Mercator (EPSG:3857)
- Metadata extracted from original filenames and preserved
- One file (WY_MuleDeer_LakeDeSmet_Routes.shp) could not be opened and was skipped
- Species codes standardized where possible (MD → MuleDeer, PR → Pronghorn, ELK → Elk)

## Source Data
USGS Ungulate Migration Data, Volumes 1-5
- Volume 1: 2019 data
- Volume 2: 2020 data  
- Volume 3-5: Various years

## Usage Example

```python
from osgeo import ogr

# Open the GeoParquet file
ds = ogr.Open('usgs_ungulates_all.parquet')
layer = ds.GetLayer(0)

# Query mule deer corridors in Wyoming
layer.SetAttributeFilter("species = 'MuleDeer' AND state = 'WY' AND object_type = 'Corridors'")

for feature in layer:
    herd = feature.GetField('herd')
    year = feature.GetField('year')
    print(f"Herd: {herd}, Year: {year}")
```

## Web Mapping

The Web Mercator projection (EPSG:3857) makes this data ready for use with web mapping libraries like:
- MapLibre GL JS
- Leaflet
- OpenLayers
- Mapbox GL JS

Convert to vector tiles (PMTiles, MBTiles) for optimal web performance.

## Citation
Please cite the original USGS data sources when using this combined dataset.

## Processing Script
Generated using: `merge_all_volumes.py`
Date: October 23, 2025
