"""
Student Name : Zahid Raja
ERP Number   : RU-25-11656
Unit         : Unit 4
Question     : Q4.1 – Multi-File Log Analyzer & Report Generator
"""

import os
from collections import Counter


def analyze_logs(log_files: list, report_path: str) -> None:
    """Parse multiple log files and generate a consolidated summary report."""
    level_counts = Counter()
    errors = []
    warnings = []
    total_lines = 0

    for filepath in log_files:
        if not os.path.exists(filepath):
            print(f"[WARNING] Log file not found: {filepath}")
            continue
        filename = os.path.basename(filepath)
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                total_lines += 1
                parts = [p.strip() for p in line.split("|")]
                if len(parts) == 3:
                    timestamp, level, message = parts
                    level_counts[level] += 1
                    if level == "ERROR":
                        errors.append(f"[{filename}] {timestamp} - {message}")
                    elif level == "WARNING":
                        warnings.append(f"[{filename}] {timestamp} - {message}")

    report_lines = [
        "=== MULTI-FILE LOG ANALYSIS REPORT ===",
        f"Files Analyzed : {len(log_files)}",
        f"Total Entries  : {total_lines}",
        "",
        "--- Severity Breakdown ---",
        f"INFO     : {level_counts['INFO']}",
        f"WARNING  : {level_counts['WARNING']}",
        f"ERROR    : {level_counts['ERROR']}",
        "",
        "--- Warnings ---",
    ] + (warnings if warnings else ["None"]) + [
        "",
        "--- Errors ---",
    ] + (errors if errors else ["None"])

    report_text = "\n".join(report_lines)
    with open(report_path, "w", encoding="utf-8") as out:
        out.write(report_text)

    print(report_text)
    print(f"\nReport saved to: {report_path}")


if __name__ == "__main__":
    curr_dir = os.path.dirname(os.path.abspath(__file__))
    files = [
        os.path.join(curr_dir, "app_server.log"),
        os.path.join(curr_dir, "auth_server.log"),
    ]
    output_report = os.path.join(curr_dir, "log_analysis_report.txt")
    analyze_logs(files, output_report)
