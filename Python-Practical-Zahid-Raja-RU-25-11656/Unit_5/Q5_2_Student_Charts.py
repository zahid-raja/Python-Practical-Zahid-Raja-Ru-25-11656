"""
Student Name : Zahid Raja
ERP Number   : RU-25-11656
Unit         : Unit 5
Question     : Q5.2 – Multi-Chart Student Performance Report
"""

import os
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for saving PNG charts
import matplotlib.pyplot as plt
import pandas as pd


def generate_performance_dashboard(csv_path: str, output_png: str) -> None:
    """Create a 2x2 multi-chart student performance dashboard."""
    df = pd.read_csv(csv_path)
    subjects = ["Python", "Math", "DBMS", "Networks"]
    df["Average"] = df[subjects].mean(axis=1)

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle("Student Performance Report - Zahid Raja (RU-25-11656)", fontsize=14, fontweight="bold")

    # Chart 1: Average Score per Student (Bar)
    axes[0, 0].bar(df["Name"], df["Average"], color="#2b6cb0")
    axes[0, 0].set_title("Average Score by Student")
    axes[0, 0].set_ylabel("Average Marks")
    axes[0, 0].set_ylim(0, 100)
    axes[0, 0].tick_params(axis="x", rotation=20)

    # Chart 2: Subject-wise Class Average (Horizontal Bar)
    subj_avg = df[subjects].mean()
    axes[0, 1].barh(subj_avg.index, subj_avg.values, color="#38a169")
    axes[0, 1].set_title("Class Average by Subject")
    axes[0, 1].set_xlabel("Average Marks")
    axes[0, 1].set_xlim(0, 100)

    # Chart 3: Score Trends Across Subjects (Line)
    for _, row in df.iterrows():
        axes[1, 0].plot(subjects, row[subjects].values, marker="o", label=row["Name"])
    axes[1, 0].set_title("Student Score Trends")
    axes[1, 0].set_ylabel("Marks")
    axes[1, 0].set_ylim(50, 100)
    axes[1, 0].legend(fontsize=7, loc="lower left")

    # Chart 4: Score Distribution (Box Plot)
    axes[1, 1].boxplot([df[s].values for s in subjects], labels=subjects)
    axes[1, 1].set_title("Subject Score Distribution")
    axes[1, 1].set_ylabel("Marks")

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig(output_png, dpi=150)
    plt.close()
    print(f"Dashboard chart saved successfully to: {output_png}")


if __name__ == "__main__":
    curr_dir = os.path.dirname(os.path.abspath(__file__))
    scores_file = os.path.join(curr_dir, "student_scores.csv")
    chart_file = os.path.join(curr_dir, "student_performance_dashboard.png")
    generate_performance_dashboard(scores_file, chart_file)
