import json

# Convert JSON to geoJSON file

# Set up input and output files. Adjust filenames accordingly
input_file = "filename.json"
output_file = "OUT_filename.geojson"

# Load input json data from file
with open(input_file, "r", encoding="utf-8") as file:
    data = json.load(file)

# Geojson structure
geojson = {
    "type": "FeatureCollection",
    "features": []
}

# Reformat/convert to geojson feature
for item in data:
    try:
        feature = {
            # Adjust according to the data in your json file
            "type": "Feature",
            "properties": {
                "file_number": item.get("file_number", None),
                "created_date": item.get("created_date", None),
                "application_type": item.get("application_type", None),
                "address": item.get("address", None),
                "zone_change": item.get("zone_change", None),
                "status": item.get("status", None),
                "council_public_hearing_date": item.get("council_public_hearing_date", None),
                "council_approval_date": item.get("council_approval_date", None),
                "planner_description": item.get("planner_description", None),
                "planner_contact": item.get("planner_contact", None),
                "latitude": item.get("latitude", None),
                "longitude": item.get("longitude", None)
            },
            "geometry": {
                # Adjust geometry type accordingly
                "type": "Point",
                "coordinates": [
                    float(item["longitude"]),
                    float(item["latitude"])
                ]
            }
        }
        geojson["features"].append(feature)
    except (KeyError, ValueError) as error:
        print(f"Skipping record due to error: {error}")

# Save geojson to file
with open(output_file, "w") as f:
    json.dump(geojson, f, indent=2)

print(f"Formatting and conversion complete! Saved to {output_file}")