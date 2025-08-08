# db.py
import json
import os

report_file = "waste_reports.json"

def save_report(username, image_path, waste_type, lat, lon):
    report = {
        "user": username,
        "image": image_path,
        "waste": waste_type,
        "latitude": lat,
        "longitude": lon
    }

    if os.path.exists(report_file):
        with open(report_file, 'r') as f:
            data = json.load(f)
    else:
        data = []

    data.append(report)

    with open(report_file, 'w') as f:
        json.dump(data, f, indent=4)
