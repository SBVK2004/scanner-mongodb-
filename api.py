import os
import sys
from flask import Flask, request, jsonify
from threading import Thread
import re

# Explicitly set the project root based on your folder name
# This adds the Project_voltsec directory to the Python path
project_root = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Project_voltsec')
sys.path.append(project_root)

# Now your imports will work correctly
from scanner.scanner import scan_modules
from db_connect import MongoDB

app = Flask(__name__)
db_instance = MongoDB()

@app.route("/")
def home():
    return "Voltsec Scanner API is running!"

@app.route("/scan/start", methods=["POST"])
def start_scan_endpoint():
    data = request.json
    target = data.get("target")

    if not target:
        return jsonify({"error": "No target provided"}), 400

    thread = Thread(target=scan_modules, args=(target,))
    thread.start()

    return jsonify({"message": f"Scan for {target} has been initiated."})

@app.route("/reports", methods=["GET"])
def get_reports_endpoint():
    if not db_instance.client:
        return jsonify({"error": "Database not connected"}), 500

    reports_cursor = db_instance.scanned_code_collection.find({}, {'_id': 0})
    reports = list(reports_cursor)

    return jsonify(reports)

@app.route("/report/<scan_id>", methods=["GET"])
def get_report_by_id(scan_id):
    if not db_instance.client:
        return jsonify({"error": "Database not connected"}), 500
    
    report = db_instance.scanned_code_collection.find_one({"scan_id": scan_id}, {'_id': 0})

    if report:
        return jsonify(report)
    else:
        return jsonify({"error": f"Report with ID '{scan_id}' not found"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)