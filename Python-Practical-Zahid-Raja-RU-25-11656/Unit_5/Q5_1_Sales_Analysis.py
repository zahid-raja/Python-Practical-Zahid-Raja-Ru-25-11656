"""
Student Name : Zahid Raja
ERP Number   : RU-25-11656
Unit         : Unit 5
Question     : Q5.1 – End-to-End Sales Data Cleaning & Aggregation
"""

import os
import pandas as pd


def run_sales_pipeline(raw_path: str, clean_path: str) -> None:
    """Clean raw sales CSV data and produce aggregated summaries."""
    df = pd.read_csv(raw_path)
    print("=== RAW DATA SHAPE ===", df.shape)

    # 1. Remove duplicate orders
    df = df.drop_duplicates(subset=["OrderID"])

    # 2. Fill missing Quantity with median, missing UnitPrice with product mean (or overall median)
    df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())
    df["UnitPrice"] = df["UnitPrice"].fillna(df["UnitPrice"].median())

    # 3. Compute TotalSales column
    df["TotalSales"] = df["Quantity"] * df["UnitPrice"]

    # Save cleaned dataset
    df.to_csv(clean_path, index=False)

    print("=== CLEANED DATA SHAPE ===", df.shape)
    print("\n=== REGION-WISE TOTAL SALES ===")
    print(df.groupby("Region")["TotalSales"].sum().sort_values(ascending=False))

    print("\n=== PRODUCT-WISE QUANTITY & REVENUE ===")
    summary = df.groupby("Product").agg(
        Total_Units=("Quantity", "sum"),
        Total_Revenue=("TotalSales", "sum"),
    )
    print(summary)
    print(f"\nCleaned dataset saved to: {clean_path}")


if __name__ == "__main__":
    curr_dir = os.path.dirname(os.path.abspath(__file__))
    raw_file = os.path.join(curr_dir, "raw_sales.csv")
    clean_file = os.path.join(curr_dir, "cleaned_sales.csv")
    run_sales_pipeline(raw_file, clean_file)
