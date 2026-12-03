# Data Cleaning & Reporting Automation

A beginner-friendly Python project that cleans a sample sales CSV file and automatically creates a summary report.

## What it does
- Removes exact duplicate rows.
- Standardizes category and region names.
- Converts dates into a consistent format.
- Removes rows with missing/invalid required values and non-positive quantities/prices.
- Calculates revenue (Quantity × Unit Price).
- Creates a cleaned CSV and a text report with totals and category/region revenue.

## Project files
- `data/sales_raw.csv` — sample input data with intentional data-quality issues.
- `clean_and_report.py` — automation script.
- `output/` — generated output files (created when the script runs).

## Requirements
- Python 3.9 or newer
- pandas

## How to run
1. Install Python.
2. Open a terminal in this project folder.
3. Install the dependency:
   `pip install pandas`
4. Run:
   `python clean_and_report.py`

The script creates:
- `output/cleaned_sales.csv`
- `output/summary_report.txt`

## Submission
Upload this whole project folder to Google Drive or GitHub, then submit its share/repository link on the Thiranex page. For Google Drive, set General access to "Anyone with the link" as Viewer before copying the link.

## Note
This is a sample demonstration project using fictional sales data. Replace `data/sales_raw.csv` with your own permitted dataset if required.
