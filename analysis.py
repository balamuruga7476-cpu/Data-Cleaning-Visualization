from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

# Load and inspect raw data
df = pd.read_csv(ROOT / "data" / "raw_sales_data.csv")
print("Raw rows and columns:", df.shape)
print("\\nMissing values before cleaning:\\n", df.isnull().sum())
print("Duplicate rows before cleaning:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Clean text and data types
for col in ["product", "region"]:
    df[col] = df[col].astype("string").str.strip().str.title()
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
for col in ["units_sold", "unit_price", "revenue"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Fill missing values
df["product"] = df["product"].fillna(df["product"].mode().iloc[0])
df["region"] = df["region"].fillna(df["region"].mode().iloc[0])
for col in ["units_sold", "unit_price"]:
    df[col] = df[col].fillna(df[col].median())

# Cap outliers using the IQR method
for col in ["units_sold", "unit_price"]:
    q1, q3 = df[col].quantile([0.25, 0.75])
    iqr = q3 - q1
    lower = max(0, q1 - 1.5 * iqr)
    upper = q3 + 1.5 * iqr
    df[col] = df[col].clip(lower=lower, upper=upper)

# Recalculate revenue after cleaning
df["revenue"] = df["units_sold"] * df["unit_price"]
df.to_csv(OUT / "cleaned_sales_data.csv", index=False)

# Summary tables
product_summary = df.groupby("product", as_index=False).agg(
    total_units=("units_sold", "sum"),
    total_revenue=("revenue", "sum"),
    average_order_value=("revenue", "mean")
).sort_values("total_revenue", ascending=False)
product_summary.to_csv(OUT / "product_summary.csv", index=False)

region_summary = df.groupby("region", as_index=False)["revenue"].sum()
region_summary.to_csv(OUT / "region_summary.csv", index=False)

# Visualizations using Matplotlib
plt.figure(figsize=(9, 5))
plt.bar(product_summary["product"], product_summary["total_revenue"])
plt.title("Total Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(OUT / "revenue_by_product.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
plt.bar(region_summary["region"], region_summary["revenue"])
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig(OUT / "revenue_by_region.png", dpi=150)
plt.close()

daily = df.groupby("order_date", as_index=False)["revenue"].sum()
plt.figure(figsize=(10, 5))
plt.plot(daily["order_date"], daily["revenue"])
plt.title("Daily Revenue Trend")
plt.xlabel("Date")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(OUT / "daily_revenue_trend.png", dpi=150)
plt.close()

print("\\nCleaned rows and columns:", df.shape)
print("\\nProduct summary:\\n", product_summary.to_string(index=False))
print("\\nCompleted! Check the outputs folder.")
