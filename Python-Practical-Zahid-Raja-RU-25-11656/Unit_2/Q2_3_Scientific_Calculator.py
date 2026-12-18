"""
Student Name : Zahid Raja
ERP Number   : RU-25-11656
Unit         : Unit 2
Question     : Q2.3 – Fault-Tolerant Scientific Calculator & Logger
"""

import logging
import math
import os

LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calculator_history.log")
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


def calculate(operation: str, a: float, b: float = None):
    """Execute scientific operations with full exception handling and logging."""
    try:
        if operation == "add":
            res = a + b
        elif operation == "sub":
            res = a - b
        elif operation == "mul":
            res = a * b
        elif operation == "div":
            if b == 0:
                raise ZeroDivisionError("Cannot divide by zero.")
            res = a / b
        elif operation == "pow":
            res = math.pow(a, b)
        elif operation == "sqrt":
            if a < 0:
                raise ValueError("Cannot compute square root of a negative number.")
            res = math.sqrt(a)
        elif operation == "log10":
            if a <= 0:
                raise ValueError("Logarithm is only defined for positive numbers.")
            res = math.log10(a)
        elif operation == "sin":
            res = math.sin(math.radians(a))
        else:
            raise ValueError(f"Unsupported operation: {operation}")

        logging.info(f"OP={operation} | a={a} | b={b} | RESULT={res:.4f}")
        return res

    except Exception as exc:
        logging.error(f"OP={operation} | a={a} | b={b} | ERROR={exc}")
        return f"Error: {exc}"


if __name__ == "__main__":
    print("=== FAULT-TOLERANT SCIENTIFIC CALCULATOR ===")
    test_cases = [
        ("add", 15, 25),
        ("div", 10, 0),
        ("sqrt", 144, None),
        ("sqrt", -9, None),
        ("log10", 1000, None),
        ("sin", 30, None),
        ("pow", 2, 8),
        ("invalid_op", 5, 5),
    ]

    for op, a, b in test_cases:
        output = calculate(op, a, b)
        if b is not None:
            print(f"{op}({a}, {b}) -> {output}")
        else:
            print(f"{op}({a}) -> {output}")

    print(f"\nAll operations logged to: {LOG_FILE}")
