from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "data" / "sales_raw.csv"
OUTPUT_DIR = ROOT / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(INPUT)

    # Remove exact duplicate rows.
    before = len(df)
    df = df.drop_duplicates()
    duplicates_removed = before - len(df)

    # Standardize text fields.
    for col in ["Customer", "Product", "Category", "Region"]:
        df[col] = df[col].astype("string").str.strip()

    df["Category"] = df["Category"].str.title()
    df["Region"] = df["Region"].str.title()

    # Parse dates from common formats; unparseable or missing dates are removed.
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce", dayfirst=True)
    missing_dates_removed = int(df["Date"].isna().sum())
    df = df.dropna(subset=["Date"])

    # Convert numeric columns safely.
    for col in ["Quantity", "Unit Price"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove rows with missing essential values or invalid non-positive quantities/prices.
    essential = ["Order ID", "Customer", "Product", "Category", "Region", "Quantity", "Unit Price"]
    rows_before_validation = len(df)
    df = df.dropna(subset=essential)
    df = df[(df["Quantity"] > 0) & (df["Unit Price"] > 0)]
    invalid_rows_removed = rows_before_validation - len(df)

    df["Quantity"] = df["Quantity"].astype(int)
    df["Revenue"] = (df["Quantity"] * df["Unit Price"]).round(2)
    df["Date"] = df["Date"].dt.strftime("%Y-%m-%d")

    cleaned_path = OUTPUT_DIR / "cleaned_sales.csv"
    df.to_csv(cleaned_path, index=False)

    total_orders = len(df)
    total_revenue = df["Revenue"].sum()
    total_units = df["Quantity"].sum()
    category_report = (
        df.groupby("Category", as_index=False)["Revenue"]
          .sum()
          .sort_values("Revenue", ascending=False)
    )
    region_report = (
        df.groupby("Region", as_index=False)["Revenue"]
          .sum()
          .sort_values("Revenue", ascending=False)
    )

    report_path = OUTPUT_DIR / "summary_report.txt"
    with report_path.open("w", encoding="utf-8") as f:
        f.write("DATA CLEANING & REPORTING AUTOMATION\n")
        f.write("=" * 38 + "\n\n")
        f.write(f"Clean records: {total_orders}\n")
        f.write(f"Units sold: {total_units}\n")
        f.write(f"Total revenue: Rs. {total_revenue:,.2f}\n\n")
        f.write("Cleaning summary\n")
        f.write("----------------\n")
        f.write(f"Exact duplicate rows removed: {duplicates_removed}\n")
        f.write(f"Rows removed for missing/invalid dates: {missing_dates_removed}\n")
        f.write(f"Rows removed for missing/invalid required values: {invalid_rows_removed}\n\n")
        f.write("Revenue by category\n")
        f.write("-------------------\n")
        for _, row in category_report.iterrows():
            f.write(f"{row['Category']}: Rs. {row['Revenue']:,.2f}\n")
        f.write("\nRevenue by region\n")
        f.write("-----------------\n")
        for _, row in region_report.iterrows():
            f.write(f"{row['Region']}: Rs. {row['Revenue']:,.2f}\n")

    print(f"Done! Cleaned data saved to: {cleaned_path}")
    print(f"Summary report saved to: {report_path}")

if __name__ == "__main__":
    main()
