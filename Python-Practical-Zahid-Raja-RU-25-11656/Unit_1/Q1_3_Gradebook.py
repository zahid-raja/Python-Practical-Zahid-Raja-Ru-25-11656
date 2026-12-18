"""
Student Name : Zahid Raja
ERP Number   : RU-25-11656
Unit         : Unit 1
Question     : Q1.3 – Immutable Student Gradebook Analytics
"""


def calculate_grade(avg: float) -> str:
    """Return letter grade based on average percentage."""
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    return "F"


def analyze_gradebook(records: tuple) -> None:
    """Analyze an immutable tuple of student grade records."""
    subjects = ("Python", "Math", "DBMS", "Networks")
    student_summaries = []

    print("=== STUDENT GRADEBOOK REPORT ===")
    print(f"{'ERP ID':<14} {'Name':<16} {'Total':<8} {'Average':<9} {'Grade'}")
    print("-" * 58)

    for erp_id, name, marks in records:
        total = sum(marks)
        avg = total / len(marks)
        grade = calculate_grade(avg)
        student_summaries.append((erp_id, name, total, avg, grade))
        print(f"{erp_id:<14} {name:<16} {total:<8} {avg:<9.2f} {grade}")

    # Class topper
    topper = max(student_summaries, key=lambda x: x[3])
    print(f"\nClass Topper: {topper[1]} ({topper[0]}) with {topper[3]:.2f}% average")

    # Subject-wise analytics
    print("\n=== SUBJECT-WISE ANALYTICS ===")
    for idx, subject in enumerate(subjects):
        subject_marks = [marks[idx] for _, _, marks in records]
        print(
            f"{subject:<10} | Avg: {sum(subject_marks)/len(subject_marks):.2f} "
            f"| Max: {max(subject_marks)} | Min: {min(subject_marks)}"
        )


if __name__ == "__main__":
    # Immutable data structure: tuple of (ERP_ID, Name, (Python, Math, DBMS, Networks))
    gradebook_data = (
        ("RU-25-11656", "Zahid Raja", (92, 88, 90, 85)),
        ("RU-25-11657", "Aarav Sharma", (78, 82, 75, 80)),
        ("RU-25-11658", "Priya Patel", (95, 91, 94, 89)),
        ("RU-25-11659", "Rohan Verma", (64, 58, 70, 62)),
        ("RU-25-11660", "Neha Singh", (85, 79, 88, 84)),
    )
    analyze_gradebook(gradebook_data)
