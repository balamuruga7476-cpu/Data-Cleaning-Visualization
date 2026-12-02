# Data Cleaning & Visualization Project

A beginner-friendly Python portfolio project that cleans a raw sales dataset and creates visual reports.

## Features
- Detects missing values and duplicate records
- Removes duplicate rows
- Standardizes inconsistent product and region names
- Fills missing categories with the mode and numeric values with the median
- Detects and caps outliers using the IQR method
- Creates cleaned CSV files, summary tables, and charts

## Dataset
`data/raw_sales_data.csv` is a sample dataset created for learning. It intentionally includes missing values, duplicate rows, inconsistent labels, and extreme values. It is not real company data.

## Libraries
Python, Pandas, Matplotlib

## Run the project
```bash
pip install -r requirements.txt
python analysis.py
```

## Output files
The `outputs/` folder will contain:
- `cleaned_sales_data.csv`
- `product_summary.csv`
- `region_summary.csv`
- `revenue_by_product.png`
- `revenue_by_region.png`
- `daily_revenue_trend.png`

## Cleaning workflow
1. Load and inspect the raw CSV.
2. Check missing values and duplicates.
3. Remove exact duplicate rows.
4. Standardize text and convert data types.
5. Fill missing values using mode and median.
6. Cap outliers using the Interquartile Range (IQR) method.
7. Recalculate revenue.
8. Export cleaned data, summaries, and charts.

## GitHub upload
Create a new GitHub repository, then upload all files and folders from this project. Keep the folder structure unchanged.
