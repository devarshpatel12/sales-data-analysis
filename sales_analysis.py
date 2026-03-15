# ============================================================
# Sales Analytics Portfolio Project
# Part 1 – Python Data Analysis
# Part 2 – Power BI Dashboard Dataset Export
#
# Tools   : Python, Pandas, Matplotlib, Seaborn
# Dataset : sales_data_sample.csv
# Author  : Data Analyst Portfolio Project
# ============================================================

import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

# ─── 0. Setup ─────────────────────────────────────────────
# Create the charts output folder if it doesn't already exist
os.makedirs("charts", exist_ok=True)

# Use a clean Seaborn theme for all plots
sns.set_theme(style="whitegrid", palette="muted")

# ─── 1. Load Data ─────────────────────────────────────────
print("=" * 55)
print("  SALES ANALYTICS PORTFOLIO PROJECT")
print("=" * 55)
print("\n[1] Loading dataset...")

df = pd.read_csv("sales_data_sample.csv", encoding="unicode_escape")

print(f"    Rows loaded  : {len(df):,}")
print(f"    Columns      : {df.shape[1]}")
print(f"\n    Column names :\n    {list(df.columns)}\n")

# ─── 2. Data Cleaning & Preparation ───────────────────────
print("[2] Cleaning and preparing data...")

# 2a. Convert ORDERDATE from string → datetime
df["ORDERDATE"] = pd.to_datetime(df["ORDERDATE"], format="%m/%d/%Y %H:%M")

# 2b. Handle missing values
#     - Fill missing numeric columns with 0
#     - Fill missing text columns with 'Unknown'
for col in df.columns:
    if df[col].dtype == "object":
        df[col] = df[col].fillna("Unknown")
    else:
        df[col] = df[col].fillna(0)

# 2c. Create helper columns extracted from the order date
df["YEAR"]  = df["ORDERDATE"].dt.year    # e.g. 2003, 2004, 2005
df["MONTH"] = df["ORDERDATE"].dt.month   # 1 = January … 12 = December
df["MONTH_NAME"] = df["ORDERDATE"].dt.strftime("%b")  # 'Jan', 'Feb', …

print("    ORDERDATE converted to datetime  ✓")
print("    Missing values handled           ✓")
print("    YEAR, MONTH, MONTH_NAME columns created ✓\n")

# Quick data overview
print("    Sample rows:")
print(df[["ORDERNUMBER", "ORDERDATE", "SALES", "PRODUCTLINE",
          "COUNTRY", "CUSTOMERNAME", "YEAR", "MONTH"]].head(5).to_string(index=False))
print()

# ─── 3. Exploratory Data Analysis (EDA) ───────────────────
print("[3] Running Exploratory Data Analysis (EDA)...\n")

# ── 3a. Total Sales by Year ──────────────────────────────
sales_by_year = (
    df.groupby("YEAR")["SALES"]
    .sum()
    .reset_index()
    .rename(columns={"SALES": "TOTAL_SALES"})
    .sort_values("YEAR")
)

print("  Total Sales by Year:")
print(sales_by_year.to_string(index=False))
print()

# ── 3b. Sales by Product Line ────────────────────────────
sales_by_product = (
    df.groupby("PRODUCTLINE")["SALES"]
    .sum()
    .reset_index()
    .rename(columns={"SALES": "TOTAL_SALES"})
    .sort_values("TOTAL_SALES", ascending=False)
)

print("  Sales by Product Line:")
print(sales_by_product.to_string(index=False))
print()

# ── 3c. Sales by Country ─────────────────────────────────
sales_by_country = (
    df.groupby("COUNTRY")["SALES"]
    .sum()
    .reset_index()
    .rename(columns={"SALES": "TOTAL_SALES"})
    .sort_values("TOTAL_SALES", ascending=False)
)

print("  Top 10 Countries by Sales:")
print(sales_by_country.head(10).to_string(index=False))
print()

# ── 3d. Monthly Sales Trend (across all years) ───────────
# Group by year + month to get a time-series of monthly revenue
monthly_sales = (
    df.groupby(["YEAR", "MONTH"])["SALES"]
    .sum()
    .reset_index()
    .rename(columns={"SALES": "TOTAL_SALES"})
    .sort_values(["YEAR", "MONTH"])
)

# Create a readable label like "2003-Jan" for the x-axis
monthly_sales["PERIOD"] = (
    monthly_sales["YEAR"].astype(str) + "-" +
    pd.to_datetime(monthly_sales["MONTH"], format="%m").dt.strftime("%b")
)

# ── 3e. Top 10 Customers by Revenue ──────────────────────
top_customers = (
    df.groupby("CUSTOMERNAME")["SALES"]
    .sum()
    .reset_index()
    .rename(columns={"SALES": "TOTAL_SALES"})
    .sort_values("TOTAL_SALES", ascending=False)
    .head(10)
)

print("  Top 10 Customers by Revenue:")
print(top_customers.to_string(index=False))
print()

# ─── 4. Visualizations ────────────────────────────────────
print("[4] Generating charts...\n")

# Helper: save figure and confirm
def save_chart(filename):
    path = os.path.join("charts", filename)
    plt.tight_layout()
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"    Saved → charts/{filename}")


# ── Chart 1: Bar Chart – Total Sales by Year ─────────────
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(
    sales_by_year["YEAR"].astype(str),
    sales_by_year["TOTAL_SALES"],
    color=sns.color_palette("muted", len(sales_by_year)),
    edgecolor="white",
    linewidth=0.8,
)

# Annotate each bar with the dollar value
for bar in bars:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        height + 5000,
        f"${height:,.0f}",
        ha="center", va="bottom", fontsize=10, fontweight="bold",
    )

ax.set_title("Total Sales by Year", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Year", fontsize=11)
ax.set_ylabel("Total Sales (USD)", fontsize=11)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
save_chart("sales_by_year.png")


# ── Chart 2: Pie Chart – Sales by Product Line ───────────
fig, ax = plt.subplots(figsize=(8, 7))
wedge_props = {"linewidth": 1.5, "edgecolor": "white"}

wedges, texts, autotexts = ax.pie(
    sales_by_product["TOTAL_SALES"],
    labels=sales_by_product["PRODUCTLINE"],
    autopct="%1.1f%%",
    startangle=140,
    wedgeprops=wedge_props,
    colors=sns.color_palette("pastel", len(sales_by_product)),
)

for text in autotexts:
    text.set_fontsize(9)

ax.set_title("Sales Distribution by Product Line", fontsize=14,
             fontweight="bold", pad=20)
save_chart("sales_by_product.png")


# ── Chart 3: Line Chart – Monthly Sales Trend ────────────
fig, ax = plt.subplots(figsize=(14, 5))

ax.plot(
    monthly_sales["PERIOD"],
    monthly_sales["TOTAL_SALES"],
    marker="o", markersize=5,
    color="#2c7be5", linewidth=2,
)

# Shade the area under the line for a polished look
ax.fill_between(monthly_sales["PERIOD"], monthly_sales["TOTAL_SALES"],
                alpha=0.15, color="#2c7be5")

ax.set_title("Monthly Sales Trend (2003 – 2005)", fontsize=14,
             fontweight="bold", pad=15)
ax.set_xlabel("Month", fontsize=11)
ax.set_ylabel("Total Sales (USD)", fontsize=11)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))

# Rotate x-axis labels for readability
plt.xticks(rotation=45, ha="right", fontsize=8)
save_chart("sales_trend.png")


# ── Chart 4: Horizontal Bar Chart – Top 10 Customers ─────
fig, ax = plt.subplots(figsize=(10, 6))

# Sort ascending so the highest bar sits at the top
top_customers_sorted = top_customers.sort_values("TOTAL_SALES")

colors = sns.color_palette("Blues_d", len(top_customers_sorted))
ax.barh(
    top_customers_sorted["CUSTOMERNAME"],
    top_customers_sorted["TOTAL_SALES"],
    color=colors,
    edgecolor="white",
)

# Annotate each bar
for i, (val, name) in enumerate(zip(top_customers_sorted["TOTAL_SALES"],
                                     top_customers_sorted["CUSTOMERNAME"])):
    ax.text(val + 1000, i, f"${val:,.0f}", va="center", fontsize=9)

ax.set_title("Top 10 Customers by Revenue", fontsize=14,
             fontweight="bold", pad=15)
ax.set_xlabel("Total Sales (USD)", fontsize=11)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
save_chart("top_customers.png")


# ─── 5. Business Insights ─────────────────────────────────
print()
print("=" * 55)
print("  BUSINESS INSIGHTS")
print("=" * 55)

# Insight 1 – Best performing year
best_year     = sales_by_year.loc[sales_by_year["TOTAL_SALES"].idxmax()]
worst_year    = sales_by_year.loc[sales_by_year["TOTAL_SALES"].idxmin()]

print(f"\n  Highest Revenue Year : {int(best_year['YEAR'])} "
      f"(${best_year['TOTAL_SALES']:,.2f})")
print(f"  Lowest  Revenue Year : {int(worst_year['YEAR'])} "
      f"(${worst_year['TOTAL_SALES']:,.2f})")

# Insight 2 – Top product line
top_product = sales_by_product.iloc[0]
print(f"\n  Top Product Line     : {top_product['PRODUCTLINE']} "
      f"(${top_product['TOTAL_SALES']:,.2f})")

# Insight 3 – Top customer
top_cust = top_customers.iloc[0]
print(f"  Top Customer         : {top_cust['CUSTOMERNAME']} "
      f"(${top_cust['TOTAL_SALES']:,.2f})")

# Insight 4 – Top country
top_country = sales_by_country.iloc[0]
print(f"  Top Country          : {top_country['COUNTRY']} "
      f"(${top_country['TOTAL_SALES']:,.2f})")

# Insight 5 – Peak sales month across the entire dataset
peak_month_row = monthly_sales.loc[monthly_sales["TOTAL_SALES"].idxmax()]
print(f"  Peak Sales Month     : {peak_month_row['PERIOD']} "
      f"(${peak_month_row['TOTAL_SALES']:,.2f})")

# Insight 6 – Number of unique customers
unique_customers = df["CUSTOMERNAME"].nunique()
print(f"\n  Unique Customers     : {unique_customers}")
print(f"  Total Orders         : {df['ORDERNUMBER'].nunique():,}")
total_revenue = df["SALES"].sum()
print(f"  Total Revenue (all)  : ${total_revenue:,.2f}")

print("\n" + "=" * 55)
print("  All charts saved to the charts/ folder.")
print("=" * 55 + "\n")

# ─── 6. Power BI Dashboard Dataset Export ─────────────────
# Part 2 of this portfolio project exports a clean, slim CSV
# that can be imported directly into Power BI (or Tableau)
# to build an interactive sales dashboard.
print("[6] Exporting Power BI dashboard dataset...")

# Select only the columns a BI dashboard needs
DASHBOARD_COLS = [
    "ORDERDATE",   # Full datetime – use for date hierarchy in Power BI
    "YEAR",        # Numeric year  – easy slicer / axis field
    "MONTH",       # Numeric month – sort months correctly
    "MONTH_NAME",  # Short name    – display label on charts
    "PRODUCTLINE", # Product category
    "CUSTOMERNAME",# Customer name
    "COUNTRY",     # Geography field – enables map visuals
    "TERRITORY",   # Region grouping (NA / EMEA / APAC / Japan)
    "DEALSIZE",    # Small / Medium / Large – filter/slicer
    "SALES",       # Revenue (USD) – the main measure
    "QUANTITYORDERED",  # Units sold
    "STATUS",      # Order status (Shipped, Cancelled, etc.)
]

dashboard_df = df[DASHBOARD_COLS].copy()

# Convert ORDERDATE back to a clean string for CSV compatibility
dashboard_df["ORDERDATE"] = dashboard_df["ORDERDATE"].dt.strftime("%Y-%m-%d")

# Round SALES to 2 decimal places for cleanliness
dashboard_df["SALES"] = dashboard_df["SALES"].round(2)

# Save to CSV
dashboard_df.to_csv("sales_dashboard_data.csv", index=False)

print(f"    Rows exported : {len(dashboard_df):,}")
print(f"    Columns       : {list(dashboard_df.columns)}")
print("    Saved → sales_dashboard_data.csv  ✓")

print("\n" + "=" * 55)
print("  PART 1 + PART 2 COMPLETE")
print("=" * 55)
print("  Charts   → charts/")
print("  BI data  → sales_dashboard_data.csv")
print("=" * 55 + "\n")
