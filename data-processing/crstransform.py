from osgeo import ogr, osr

# This script uses GDAL to transform json/geojson files from one CRS to another
# Resolves Error: Invalid LngLat latitude value: must be between -90 and 90

# Set input and output geoJSON
input_geoJSON = 'inputfilename.json' # Change according to needs
output_geoJSON = 'filename_OUT.geojson' # Change according to needs

# Open the input file and get driver
driver = ogr.GetDriverByName('GeoJSON')
dataSource = driver.Open(input_geoJSON, 0)
