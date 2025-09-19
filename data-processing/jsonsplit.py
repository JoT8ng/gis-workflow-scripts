import json

# Split JSON into geoJSON files

# When working with large JSON files that store multiple geoJSONs as an array, this code splits it into individual geoJSON files so that they can be read on QGIS and ArcGIS
# Ensure input JSON files are in the same folder as this script
# Output geoJSON files will be saved in the same folder as this script

# Open and read JSON file to be split
with open("filename.json", "r") as file: # Adjust filename accordingly
    inputFile = json.load(file)

# Loop over array of geoJSON in input file
for i, feature in enumerate(inputFile):
    # Create output filename
    outputFile = f"filename_SPLIT{i + 1}.geojson" # Adjust filename accordingly
    # Save each geoJSON feature into its own output file
    with open(outputFile, "w") as file:
        json.dump(feature, file, indent = 4)
        print(f"saved {outputFile}!")

print("input JSON file has been split sucessfully")