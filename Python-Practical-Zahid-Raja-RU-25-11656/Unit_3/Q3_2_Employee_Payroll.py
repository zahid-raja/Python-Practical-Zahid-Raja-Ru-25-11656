"""
Student Name : Zahid Raja
ERP Number   : RU-25-11656
Unit         : Unit 3
Question     : Q3.2 – University Employee & Payroll System
"""

from abc import ABC, abstractmethod


class Employee(ABC):
    """Abstract base class for university employees."""

    def __init__(self, emp_id: str, name: str, department: str):
        self.emp_id = emp_id
        self.name = name
        self.department = department

    @abstractmethod
    def calculate_salary(self) -> float:
        pass

    def display_payslip(self) -> None:
        print(
            f"{self.emp_id:<8} | {self.name:<18} | {self.department:<18} "
            f"| Net Salary: Rs.{self.calculate_salary():.2f}"
        )


class Professor(Employee):
    """Full-time faculty with basic pay, HRA, and DA."""

    def __init__(self, emp_id: str, name: str, department: str, basic_pay: float):
        super().__init__(emp_id, name, department)
        self.basic_pay = basic_pay

    def calculate_salary(self) -> float:
        hra = self.basic_pay * 0.20
        da = self.basic_pay * 0.15
        pf = self.basic_pay * 0.12
        return self.basic_pay + hra + da - pf


class VisitingFaculty(Employee):
    """Part-time faculty paid per lecture hour."""

    def __init__(self, emp_id: str, name: str, department: str, hours: int, rate_per_hour: float):
        super().__init__(emp_id, name, department)
        self.hours = hours
        self.rate_per_hour = rate_per_hour

    def calculate_salary(self) -> float:
        return self.hours * self.rate_per_hour


class AdminStaff(Employee):
    """Administrative staff with fixed monthly salary and allowance."""

    def __init__(self, emp_id: str, name: str, department: str, monthly_salary: float, allowance: float):
        super().__init__(emp_id, name, department)
        self.monthly_salary = monthly_salary
        self.allowance = allowance

    def calculate_salary(self) -> float:
        return self.monthly_salary + self.allowance


if __name__ == "__main__":
    print("=== UNIVERSITY EMPLOYEE & PAYROLL SYSTEM ===")
    staff = [
        Professor("EMP101", "Dr. A. K. Verma", "Computer Science", 85000.0),
        VisitingFaculty("EMP102", "Zahid Raja", "Data Science", 40, 1200.0),
        AdminStaff("EMP103", "Suresh Kumar", "Examination Cell", 35000.0, 5000.0),
    ]

    total_payroll = 0.0
    for emp in staff:
        emp.display_payslip()
        total_payroll += emp.calculate_salary()

    print("-" * 74)
    print(f"Total Monthly University Payroll: Rs.{total_payroll:.2f}")
