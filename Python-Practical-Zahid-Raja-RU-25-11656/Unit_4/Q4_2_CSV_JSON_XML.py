"""
Student Name : Zahid Raja
ERP Number   : RU-25-11656
Unit         : Unit 4
Question     : Q4.2 – Structured Data ETL Pipeline (CSV to JSON & XML)
"""

import csv
import json
import os
import xml.etree.ElementTree as ET
from xml.dom import minidom


def extract_csv(csv_path: str) -> list:
    """Extract records from CSV into a list of dictionaries."""
    with open(csv_path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def transform_records(records: list) -> list:
    """Transform string fields into proper data types and compute bonus."""
    transformed = []
    for row in records:
        salary = float(row["salary"])
        transformed.append({
            "id": int(row["id"]),
            "name": row["name"].strip(),
            "department": row["department"].strip(),
            "role": row["role"].strip(),
            "salary": salary,
            "annual_bonus": round(salary * 0.10, 2),
        })
    return transformed


def load_json(records: list, json_path: str) -> None:
    """Write transformed records to a formatted JSON file."""
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=4)


def load_xml(records: list, xml_path: str) -> None:
    """Write transformed records to a pretty-printed XML file."""
    root = ET.Element("Employees")
    for rec in records:
        emp_elem = ET.SubElement(root, "Employee", id=str(rec["id"]))
        for key, value in rec.items():
            if key != "id":
                child = ET.SubElement(emp_elem, key)
                child.text = str(value)

    rough_xml = ET.tostring(root, encoding="utf-8")
    pretty_xml = minidom.parseString(rough_xml).toprettyxml(indent="    ")
    with open(xml_path, "w", encoding="utf-8") as f:
        f.write(pretty_xml)


if __name__ == "__main__":
    curr_dir = os.path.dirname(os.path.abspath(__file__))
    csv_file = os.path.join(curr_dir, "employees.csv")
    json_file = os.path.join(curr_dir, "employees.json")
    xml_file = os.path.join(curr_dir, "employees.xml")

    print("=== RUNNING ETL PIPELINE (CSV -> JSON & XML) ===")
    raw_data = extract_csv(csv_file)
    clean_data = transform_records(raw_data)
    load_json(clean_data, json_file)
    load_xml(clean_data, xml_file)

    print(f"Extracted {len(raw_data)} records from employees.csv")
    print(f"Saved JSON output to: {json_file}")
    print(f"Saved XML output to : {xml_file}")
