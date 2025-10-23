# USGS Ungulate Migration Data - Comprehensive Processing and Visualization

This repository contains a comprehensive processing pipeline and interactive visualization of ungulate (hoofed mammal) migration data from the U.S. Geological Survey's five-volume series on ungulate migrations in the Western United States.

## Overview

We have consolidated migration data from over 367 shapefiles across 5 USGS data volumes into a unified, standardized dataset optimized for analysis and web-based visualization. The dataset includes migration routes, corridors, seasonal ranges, and stopover locations for multiple ungulate species across 10 western states.

## Source Data

This work is based on data from the following USGS publications:

### Volume 1 (2019)
Kauffman, M.J., Cagnacci, F., Chamaillé-Jammes, S., Hebblewhite, M., Hopcraft, J.G.C., Merkle, J.A., Mueller, T., Mysterud, A., Peters, W., Rolandsen, C., Steingisser, A., Meacham, J.E., Abera, K., Adamczewski, J., Aikens, E.O., Bartlam-Brooks, H., Bennitt, E., Berger, J., Boyd, C., Côté, S.D., Debeffe, L., Dekrout, A.S., Dejid, N., Donadio, E., Dziba, L., Fagan, W.F., Fischer, C., Focardi, S., Fryxell, J.M., Fynn, R.W.S., Geremia, C., González, B.A., Gunn, A., Gurarie, E., Heurich, M., Hilty, J., Hurley, M., Johnson, A., Joly, K., Kaczensky, P., Kendall, C.J., Kochkarev, P., Kolpaschikov, L., Kowalczyk, R., van Langevelde, F., Li, B.V., Lobora, A.L., Loison, A., Madiri, T.H., Mallon, D., Marchand, P., Medellin, R.A., Meisingset, E., Merrill, E., Middleton, A.D., Monteith, K.L., Morjan, M., Morrison, T.A., Mumme, S., Naidoo, R., Novaro, A., Ogutu, J.O., Olson, K.A., Oteng-Yeboah, A., Ovejero, R.J.A., Owen-Smith, N., Paasivaara, A., Packer, C., Panchenko, D., Pedrotti, L., Plumptre, A.J., Rolandsen, C.M., Said, S., Salemgareyev, A., Savchenko, A., Savchenko, P., Sawyer, H., Selebatso, M., Skroch, M., Solberg, E., Stabach, J.A., Strand, O., Suitor, M.J., Tachiki, Y., Trainor, A., Tshipa, A., Virani, M.Z., Vynne, C., Ward, S., Wittemyer, G., Xu, W., and Goheen, J.R., 2021, Mapping out a future for ungulate migrations: Science, v. 372, no. 6542, p. 566–569, https://doi.org/10.1126/science.abf0998

**Data Release**: Kauffman, M.J., Meacham, J.E., Sawyer, H., Steingisser, A., Rudd, W., and Ostermann-Kelm, S., 2020, Ungulate Migrations of the Western United States, Volume 1 (ver. 2.0, August 2020): U.S. Geological Survey data release, https://doi.org/10.5066/P9O9SLEL

### Volume 2 (2020)
**Data Release**: Kauffman, M.J., Meacham, J.E., Sawyer, H., Steingisser, A., Rudd, W., and Ostermann-Kelm, S., 2020, Ungulate Migrations of the Western United States, Volume 2: U.S. Geological Survey data release, https://doi.org/10.5066/P9Z5K0SX

### Volume 3 (2021)
**Data Release**: Kauffman, M.J., Meacham, J.E., Sawyer, H., Steingisser, A., Rudd, W., and Ostermann-Kelm, S., 2021, Ungulate Migrations of the Western United States, Volume 3: U.S. Geological Survey data release, https://doi.org/10.5066/P9ZHMFRD

### Volume 4 (2022)
**Data Release**: Kauffman, M.J., Meacham, J.E., Sawyer, H., Steingisser, A., Rudd, W., Ostermann-Kelm, S., and Kinsey, J., 2022, Ungulate Migrations of the Western United States, Volume 4: U.S. Geological Survey data release, https://doi.org/10.5066/P9NDOW3P

### Volume 5 (2024)
**Scientific Investigations Report**: Kauffman, M.J., Meacham, J.E., Sawyer, H., Steingisser, A., Rudd, W.D., Ostermann-Kelm, S., and Kinsey, J., 2024, Ungulate Migrations of the Western United States, Volume 5: U.S. Geological Survey Scientific Investigations Report 2024-5111, 120 p., https://doi.org/10.3133/sir20245111

**Data Release**: Kauffman, M.J., Meacham, J.E., Sawyer, H., Steingisser, A., Rudd, W., Ostermann-Kelm, S., and Kinsey, J., 2024, Ungulate Migrations of the Western United States, Volume 5: U.S. Geological Survey data release, https://doi.org/10.5066/P13TLJD4

## Dataset Summary

### Coverage
- **Total Features**: 16,845 spatial features
- **Species**: Mule Deer, Elk, Pronghorn, Moose, White-tailed Deer
- **Geographic Extent**: 10 Western U.S. states (WY, CA, AZ, WA, UT, NM, NV, OR, ID)
- **Temporal Coverage**: 1999-2021
- **Feature Types**: Migration Routes, Corridors, Winter Ranges, Annual Ranges, Stopovers

### Species Distribution
- **Mule Deer**: 10,710 features (63.6%)
- **Elk**: 3,539 features (21.0%)
- **Pronghorn**: 2,298 features (13.6%)
- **Moose**: 43 features (0.3%)
- **Other Deer**: 4 features (<0.1%)

### Object Types
- **Routes**: 13,036 features (migration paths)
- **Winter Range**: 1,142 features
- **Corridors**: 1,111 features (identified migration corridors)
- **Annual Range**: 85 features
- **Stopovers**: 77 features (stopover locations)

## Data Products

### 1. Comprehensive GeoParquet
**File**: `usgs_ungulates_all.parquet` (439 MB)

A unified spatial dataset combining all 5 volumes with:
- **Projection**: Web Mercator (EPSG:3857) for web mapping compatibility
- **22 Standardized Fields** preserving all original shapefile attributes
- **Geometry Types**: Lines (migration routes) and Polygons (ranges/corridors)

#### Field Descriptions

| Field | Type | Description | % Populated |
|-------|------|-------------|-------------|
| `species` | String | Species name (Elk, MuleDeer, Pronghorn, Moose, etc.) | 83.4% |
| `state` | String | State or state combination (WY, CA, AZ, IDNV, etc.) | 83.4% |
| `herd` | String | Herd or population name | 83.6% |
| `object_type` | String | Feature type (Routes, Corridors, WinterRange, etc.) | 83.4% |
| `volume` | Integer | Source volume number (1-5) | 100.0% |
| `source_file` | String | Original shapefile name | 100.0% |
| `data_type` | String | Data type classification | 28.9% |
| `contour` | String | Contour information (e.g., "10", "50") | 1.1% |
| `mig_id` | String | Migration ID from GPS collar data | 58.7% |
| `gridcode` | Real | Grid code value from analysis | 15.6% |
| `feature_id` | String | Original feature ID | 53.3% |
| `first_date` | String | First date of observation/tracking | 65.3% |
| `last_date` | String | Last date of observation/tracking | 65.3% |
| `year` | Real | Year of data collection | 47.4% |
| `season` | String | Season (sp=spring, fa=fall, etc.) | 46.4% |
| `layer_num` | Real | Layer number from multi-layer datasets | 0.2% |
| `quantile` | Real | Quantile value for probability surfaces | 0.2% |
| `individual_year` | String | Individual animal ID and year | 16.7% |
| `shape_length` | Real | Length in meters | 8.9% |
| `shape_area` | Real | Area in square meters | 4.1% |
| `level` | String | Use level (Low, High, etc.) | 0.7% |
| `details` | String | Additional feature details | 2.3% |

### 2. PMTiles Vector Tiles
**File**: `usgs_ungulates_all.pmtiles` (149 MB)

Cloud-optimized vector tiles for efficient web mapping:
- **Zoom Levels**: 4-14 (regional to detailed viewing)
- **Layer Name**: `ungulates`
- **Format**: PMTiles v3 (single-file archive)
- **Optimization**: Drop-densest-as-needed with extended zoom levels
- **Simplification**: Level 10 for smooth performance

### 3. Interactive Web Map
**File**: `usgs_ungulates_all_map.html`

A comprehensive MapLibre GL JS-based interactive map featuring:

#### Visualization Features
- **Dual Basemap**: National Geographic base with MapTiler hillshade and 3D terrain
- **Color Schemes**: Toggle between coloring by Species or Season
- **Layer Controls**: Separate toggles for range fills, outlines, and route lines

#### Filtering Capabilities
- **Year Range**: Slider controls for 1999-2021
- **Species**: Mule Deer, Elk, Pronghorn, Moose, Other Deer
- **Season**: Spring, Fall, Winter, Unknown/Year-round
- **Object Type**: Routes, Corridors, Winter Range, Annual Range, Stopovers
- **Geographic**: All states/regions individually toggleable

#### Interactive Elements
- **Popups**: Click features to see species, herd, season, year, etc.
- **Dynamic Legend**: Updates based on color scheme selection
- **Navigation**: Pan, zoom, rotate, pitch, fullscreen
- **Cursor Feedback**: Pointer changes on hover over features

## Technical Details

### Processing Pipeline

1. **Data Consolidation** (`merge_all_volumes.py`)
   - Scanned 5 volumes for all shapefiles (Routes, Corridors, Ranges, Stopovers)
   - Parsed metadata from filenames (species, state, herd, object type)
   - Standardized field names across volumes
   - Reprojected from NAD83 Albers (EPSG:5072) to Web Mercator (EPSG:3857)
   - Combined 367 shapefiles into single GeoParquet

2. **Vector Tile Generation**
   - Converted GeoParquet to GeoJSONSeq using GDAL/OGR
   - Generated PMTiles using Tippecanoe with optimized settings:
     - Adaptive feature dropping to stay under tile size limits
     - Extended zoom levels to preserve data
     - Geometry simplification for web performance

3. **Web Visualization**
   - MapLibre GL JS for vector tile rendering
   - PMTiles protocol for efficient tile loading
   - Dynamic filtering using MapLibre expressions
   - Responsive design for desktop and mobile

### Software Requirements

- **GDAL/OGR** 3.10+ (GeoParquet support)
- **Tippecanoe** v2.72.0+ (PMTiles generation)
- **Python** 3.8+ with osgeo bindings
- **Modern Web Browser** with WebGL support

### Standardization Notes

The following field mappings were applied to standardize data across volumes:

- **Migration IDs**: `mig` + `AID` → `mig_id`
- **Feature IDs**: `id` + `ID` + `OBJECTID` → `feature_id`
- **Temporal**: `firstdate` + `FirstDate` → `first_date`, `lastdate` + `LastDate` → `last_date`
- **Spatial Metrics**: `Shape_Leng` + `MILES` + `Miles` → `shape_length`
- **Population**: `Herd` + `HERDNAME` + `Name` → `herd`

## Usage Examples

### Loading GeoParquet in Python

```python
from osgeo import ogr

# Open the GeoParquet file
ds = ogr.Open('usgs_ungulates_all.parquet')
layer = ds.GetLayer(0)

# Query mule deer spring migrations in Wyoming
layer.SetAttributeFilter("species = 'MuleDeer' AND state = 'WY' AND season = 'sp'")

for feature in layer:
    herd = feature.GetField('herd')
    year = feature.GetField('year')
    print(f"Herd: {herd}, Year: {year}")
```

### Loading GeoParquet in R

```r
library(sf)

# Read the GeoParquet file
ungulates <- st_read("usgs_ungulates_all.parquet")

# Filter for elk corridors
elk_corridors <- ungulates %>%
  filter(species == "Elk", object_type == "Corridors")

# Plot
plot(st_geometry(elk_corridors), col = "orange")
```

### Using PMTiles in Web Maps

```javascript
// Add PMTiles protocol
let protocol = new pmtiles.Protocol();
maplibregl.addProtocol('pmtiles', protocol.tile);

// Add to MapLibre map
map.addSource('ungulates', {
    type: 'vector',
    url: 'pmtiles://path/to/usgs_ungulates_all.pmtiles'
});

map.addLayer({
    id: 'migration-routes',
    type: 'line',
    source: 'ungulates',
    'source-layer': 'ungulates',
    filter: ['==', ['geometry-type'], 'LineString'],
    paint: {
        'line-color': '#E69F00',
        'line-width': 2
    }
});
```

## File Organization

```
.
├── usgs_ungulates_all.parquet       # Main GeoParquet dataset (439 MB)
├── usgs_ungulates_all.pmtiles       # Vector tiles (149 MB)
├── usgs_ungulates_all_map.html      # Interactive web map
├── merge_all_volumes.py              # Processing script
├── UNGULATES_ALL_README.md           # Detailed field documentation
├── chat_history.md                   # Processing history
├── README.md                         # This file
└── raw/                              # Original shapefiles (330 files)
    ├── volume-1/                     # 67 shapefiles from Volume 1
    ├── volume-2/                     # 96 shapefiles from Volume 2
    ├── volume-3/                     # 69 shapefiles from Volume 3
    ├── volume-4/                     # 69 shapefiles from Volume 4
    └── volume-5/                     # 66 shapefiles from Volume 5
```

## Data Quality Notes

- One file (WY_MuleDeer_LakeDeSmet_Routes.shp) could not be opened and was excluded
- Some features lack temporal metadata (year, season, dates) as this information was not collected for all populations
- Field population varies by volume and data collection methodology
- Features with no year data represent year-round ranges or data where collection year is not applicable

## Citation

If you use this processed dataset, please cite both this work and the original USGS data releases:

### This Work
```
Processed USGS Ungulate Migration Dataset (2025). Consolidated from five volumes 
of USGS ungulate migration data. Available at: [repository URL]
```

### Original USGS Data
Please cite all relevant volume data releases listed in the Source Data section above.

## License

The source data is public domain as a U.S. Government work. This processing work is provided "as-is" for research and conservation purposes.

## Acknowledgments

Data collection and compilation by the U.S. Geological Survey, led by Matthew J. Kauffman and colleagues. This work represents collaborations with numerous state wildlife agencies, universities, and conservation organizations across the Western United States.

## Contact

For questions about the source data, contact the USGS Wyoming Cooperative Fish and Wildlife Research Unit.

For questions about this processing pipeline, see the chat_history.md file for details on the analysis workflow.

## Version History

- **v1.0** (October 2025): Initial comprehensive processing of all 5 volumes
  - 16,845 features from 367 shapefiles
  - Standardized 22-field schema
  - Web Mercator projection
  - Interactive visualization with season/year filtering

---

**Data Processing Date**: October 23, 2025
**GDAL Version**: 3.10.3
**Tippecanoe Version**: 2.72.0
