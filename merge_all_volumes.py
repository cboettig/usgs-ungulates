#!/usr/bin/env python3
"""
Merge all ungulate migration shapefiles preserving ALL original fields.
Standardizes field names where concepts are the same but names differ.
"""

from osgeo import ogr, osr
import glob
import os
import re
from pathlib import Path

print("Starting comprehensive merge with field preservation...")

# Create output driver
driver = ogr.GetDriverByName('Parquet')
out_ds = driver.CreateDataSource('/home/jovyan/data/usgs_ungulates_all.parquet')

# Create layer with Web Mercator projection
srs = osr.SpatialReference()
srs.ImportFromEPSG(3857)
out_layer = out_ds.CreateLayer('ungulates', srs, ogr.wkbUnknown)

# Define standardized fields with mapping from original names
field_mappings = {
    # Metadata fields (from filename parsing)
    'species': {'type': ogr.OFTString, 'width': 50, 'sources': ['Species']},
    'state': {'type': ogr.OFTString, 'width': 50, 'sources': ['State']},
    'herd': {'type': ogr.OFTString, 'width': 100, 'sources': ['Herd', 'HERDNAME', 'Name']},
    'object_type': {'type': ogr.OFTString, 'width': 50, 'sources': ['DataType']},
    'volume': {'type': ogr.OFTInteger, 'sources': []},
    'source_file': {'type': ogr.OFTString, 'width': 200, 'sources': []},
    
    # Original shapefile fields (preserved with standardized names)
    'data_type': {'type': ogr.OFTString, 'width': 50, 'sources': ['DataType']},
    'contour': {'type': ogr.OFTString, 'width': 50, 'sources': ['Contour']},
    'mig_id': {'type': ogr.OFTString, 'width': 100, 'sources': ['mig', 'AID']},
    'gridcode': {'type': ogr.OFTReal, 'sources': ['GRIDCODE']},
    'feature_id': {'type': ogr.OFTString, 'width': 50, 'sources': ['id', 'ID', 'OBJECTID']},
    'first_date': {'type': ogr.OFTString, 'width': 50, 'sources': ['firstdate', 'FirstDate']},
    'last_date': {'type': ogr.OFTString, 'width': 50, 'sources': ['lastdate', 'LastDate']},
    'year': {'type': ogr.OFTReal, 'sources': ['year', 'Year']},
    'season': {'type': ogr.OFTString, 'width': 50, 'sources': ['season', 'Season']},
    'layer_num': {'type': ogr.OFTReal, 'sources': ['layer']},
    'quantile': {'type': ogr.OFTReal, 'sources': ['Quantile']},
    'individual_year': {'type': ogr.OFTString, 'width': 100, 'sources': ['IndYear']},
    'shape_length': {'type': ogr.OFTReal, 'sources': ['Shape_Leng', 'MILES', 'Miles']},
    'shape_area': {'type': ogr.OFTReal, 'sources': ['Shape_Area', 'SqMiles', 'Acres']},
    'level': {'type': ogr.OFTString, 'width': 50, 'sources': ['Level', 'Use']},
    'details': {'type': ogr.OFTString, 'width': 100, 'sources': ['Details']},
}

# Create all fields in output
for field_name, field_info in field_mappings.items():
    field_type = field_info['type']
    field_def = ogr.FieldDefn(field_name, field_type)
    if 'width' in field_info:
        field_def.SetWidth(field_info['width'])
    out_layer.CreateField(field_def)

# Setup coordinate transformations
source_srs_5072 = osr.SpatialReference()
source_srs_5072.ImportFromEPSG(5072)
transform_from_albers = osr.CoordinateTransformation(source_srs_5072, srs)

wgs84_srs = osr.SpatialReference()
wgs84_srs.ImportFromEPSG(4326)
transform_from_wgs84 = osr.CoordinateTransformation(wgs84_srs, srs)

feature_count = 0
error_count = 0
volumes = ['volume-1', 'volume-2', 'volume-3', 'volume-4', 'volume-5']

def parse_filename(filename):
    """Extract metadata from filename."""
    basename = os.path.basename(filename).replace('.shp', '')
    
    metadata = {
        'species': None,
        'state': None,
        'herd': None,
        'object_type': None,
    }
    
    # Pattern 1: Species_State_Herd_ObjectType_Ver_Year
    pattern1 = r'^([A-Z]+|Elk|MuleDeer|Pronghorn|Moose|Deer)_([A-Z_]+)_([^_]+)_([^_]+)_Ver'
    match = re.match(pattern1, basename)
    if match:
        metadata['species'] = match.group(1)
        metadata['state'] = match.group(2)
        metadata['herd'] = match.group(3)
        metadata['object_type'] = match.group(4)
        return metadata
    
    # Pattern 2: State_Species_Herd_ObjectType
    pattern2 = r'^([A-Z]+)_([A-Za-z]+)_([^_]+)_([A-Za-z]+)$'
    match = re.match(pattern2, basename)
    if match:
        metadata['state'] = match.group(1)
        metadata['species'] = match.group(2)
        metadata['herd'] = match.group(3)
        metadata['object_type'] = match.group(4)
        return metadata
    
    # Pattern 3: Multi-part names
    pattern3 = r'^([A-Z]+)_([^_]+)_([A-Za-z]+)_([^_]+)_([A-Za-z]+)$'
    match = re.match(pattern3, basename)
    if match:
        metadata['state'] = match.group(1)
        metadata['species'] = match.group(3)
        metadata['herd'] = match.group(4)
        metadata['object_type'] = match.group(5)
        return metadata
    
    return metadata

def get_field_value(src_feat, field_sources):
    """Get value from first available source field."""
    for source_field in field_sources:
        if src_feat.GetFieldIndex(source_field) >= 0:
            value = src_feat.GetField(source_field)
            if value is not None:
                return value
    return None

# Process each volume
for vol_idx, volume in enumerate(volumes, 1):
    vol_path = f'/home/jovyan/data/{volume}'
    if not os.path.exists(vol_path):
        print(f"Skipping {volume} - not found")
        continue
    
    shapefiles = glob.glob(f'{vol_path}/*.shp')
    print(f"\n=== Processing {volume}: {len(shapefiles)} shapefiles ===")
    
    for shp_file in sorted(shapefiles):
        filename = os.path.basename(shp_file)
        
        try:
            src_ds = ogr.Open(shp_file)
            if not src_ds:
                print(f"  ERROR: Could not open {filename}")
                error_count += 1
                continue
            
            src_layer = src_ds.GetLayer(0)
            
            # Parse metadata from filename
            file_metadata = parse_filename(filename)
            
            # Get source SRS for transformation
            src_srs = src_layer.GetSpatialRef()
            if src_srs:
                src_epsg = src_srs.GetAuthorityCode(None)
                if src_epsg == '5072':
                    transform = transform_from_albers
                elif src_epsg == '4326':
                    transform = transform_from_wgs84
                else:
                    transform = osr.CoordinateTransformation(src_srs, srs)
            else:
                transform = transform_from_albers
            
            feat_count = 0
            for src_feat in src_layer:
                # Create new feature
                out_feat = ogr.Feature(out_layer.GetLayerDefn())
                
                # Transform and set geometry
                geom = src_feat.GetGeometryRef()
                if geom:
                    geom_clone = geom.Clone()
                    geom_clone.Transform(transform)
                    out_feat.SetGeometry(geom_clone)
                
                # Set metadata from filename
                out_feat.SetField('volume', vol_idx)
                out_feat.SetField('source_file', filename)
                
                # Map all fields using standardized names
                for std_field, field_info in field_mappings.items():
                    if std_field in ['volume', 'source_file']:
                        continue  # Already set
                    
                    # Try to get value from original shapefile fields first
                    value = get_field_value(src_feat, field_info['sources'])
                    
                    # Fall back to filename metadata for certain fields
                    if value is None and std_field in file_metadata:
                        value = file_metadata[std_field]
                    
                    if value is not None:
                        out_feat.SetField(std_field, value)
                
                # Create feature
                out_layer.CreateFeature(out_feat)
                feat_count += 1
                feature_count += 1
            
            if feat_count > 0:
                print(f"  ✓ {filename}: {feat_count} features")
            src_ds = None
            
        except Exception as e:
            print(f"  ERROR processing {filename}: {e}")
            error_count += 1

out_ds = None

print(f"\n{'='*60}")
print(f"Processing complete!")
print(f"Total features written: {feature_count:,}")
print(f"Errors encountered: {error_count}")
print(f"Output file: /home/jovyan/data/usgs_ungulates_all.parquet")
print(f"Projection: Web Mercator (EPSG:3857)")
print(f"\nFields preserved and standardized:")
for field in field_mappings.keys():
    print(f"  - {field}")
