# Sales Analytics Portfolio Project 📊

A complete, beginner-friendly **Data Analyst portfolio project** that explores a real-world sales dataset in two parts:

- **Part 1 — Python Data Analysis** using Pandas, Matplotlib, and Seaborn
- **Part 2 — Power BI Dashboard Dataset** — a cleaned export ready for Power BI visualizations

Designed as a polished **GitHub portfolio project** to demonstrate core Data Analyst skills.

---

## Project Overview

This project loads a classic B2B sales dataset (2,823 order line records spanning 2003–2005), cleans it, performs exploratory data analysis (EDA), generates four publication-quality charts, prints key business insights, and exports a clean CSV ready for Power BI dashboards — all from a single Python script.

---

## Project Structure

```
sales-data-analysis/
│
├── sales_analysis.py          ← Main Python script (Part 1 + Part 2)
├── sales_data_sample.csv      ← Raw sales dataset (2,823 rows)
├── sales_dashboard_data.csv   ← Cleaned dataset for Power BI (auto-generated)
│
├── charts/                    ← Auto-generated PNG charts
│   ├── sales_by_year.png
│   ├── sales_by_product.png
│   ├── sales_trend.png
│   └── top_customers.png
│
├── requirements.txt           ← Python dependencies
└── README.md                  ← This file
```

---

## Tools & Technologies

| Tool / Library | Purpose |
|----------------|---------|
| **Python 3.8+** | Core programming language |
| **Pandas** | Data loading, cleaning, and aggregation |
| **Matplotlib** | Base charting engine |
| **Seaborn** | Styled, high-level statistical visualizations |
| **Power BI Desktop** | Interactive dashboard from `sales_dashboard_data.csv` |

---

## Dataset

`sales_data_sample.csv` — a classic sales dataset with **2,823 order line records** across **92 customers** in **19 countries**, spanning **2003–2005**.

Key columns:

| Column | Description |
|--------|-------------|
| `ORDERDATE` | Date the order was placed |
| `SALES` | Revenue for the line item (USD) |
| `PRODUCTLINE` | Category: Classic Cars, Motorcycles, Vintage Cars, etc. |
| `CUSTOMERNAME` | Name of the buying company |
| `COUNTRY` | Customer country |
| `TERRITORY` | Region: NA, EMEA, APAC, Japan |
| `DEALSIZE` | Small / Medium / Large |
| `STATUS` | Order status: Shipped, Cancelled, Resolved, etc. |

---

## Part 1 — Python Data Analysis

### How to Run

**1. Clone the repository**
```bash
git clone https://github.com/<your-username>/sales-data-analysis.git
cd sales-data-analysis
```

**2. (Optional) Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the analysis**
```bash
python sales_analysis.py
```

Both the charts and `sales_dashboard_data.csv` are created automatically.

---

### What the Script Does

| Step | Action |
|------|--------|
| **1. Load** | Read `sales_data_sample.csv` with Pandas |
| **2. Clean** | Parse `ORDERDATE` → datetime; fill nulls; add `YEAR`, `MONTH`, `MONTH_NAME` columns |
| **3. EDA** | Aggregate sales by year, product line, country, month, and customer |
| **4. Visualize** | Generate and save 4 charts to `charts/` |
| **5. Insights** | Print business summary to the terminal |
| **6. Export** | Save `sales_dashboard_data.csv` for Power BI |

---

### Charts Generated

| File | Chart Type | Insight |
|------|------------|---------|
| `sales_by_year.png` | Bar chart | Year-over-year revenue comparison |
| `sales_by_product.png` | Pie chart | Product line revenue share |
| `sales_trend.png` | Line chart | Monthly revenue trend (2003–2005) |
| `top_customers.png` | Horizontal bar | Top 10 customers by total revenue |

---

### Example Business Insights

> *(From the included dataset)*

- **Highest revenue year:** 2004 — **$4,724,162**
- **Lowest revenue year:** 2005 — **$1,791,486** *(partial year: data ends mid-2005)*
- **Top product line:** Classic Cars — **$3,919,615** (~39% of total revenue)
- **Top customer:** Euro Shopping Channel — **$912,294**
- **Top country:** USA — **$3,627,982**
- **Peak sales month:** November 2004 — **$1,089,048** *(strong Q4 seasonality)*
- **Total revenue (all years):** $10,032,628 across 307 orders from 92 customers

---

## Part 2 — Power BI Dashboard

Running `sales_analysis.py` automatically exports **`sales_dashboard_data.csv`** — a clean, BI-optimized dataset containing 12 key columns ready to import into Power BI.

### Dashboard Dataset Columns

| Column | Type | Use in Power BI |
|--------|------|-----------------|
| `ORDERDATE` | Date (YYYY-MM-DD) | Date hierarchy (Year → Month → Day) |
| `YEAR` | Integer | Slicer / axis field |
| `MONTH` | Integer | Correct numeric sort for months |
| `MONTH_NAME` | Text | Display label on charts |
| `PRODUCTLINE` | Text | Slicer, bar chart category |
| `CUSTOMERNAME` | Text | Table visual, slicer |
| `COUNTRY` | Text | Map visual (filled map) |
| `TERRITORY` | Text | Region slicer |
| `DEALSIZE` | Text | Slicer (Small/Medium/Large) |
| `SALES` | Decimal | Main measure — SUM for revenue |
| `QUANTITYORDERED` | Integer | Units sold measure |
| `STATUS` | Text | Filter out Cancelled orders |

---

### How to Build the Power BI Dashboard

**Step 1 — Import the data**
1. Open **Power BI Desktop**
2. Click **Home → Get Data → Text/CSV**
3. Select `sales_dashboard_data.csv` and click **Load**

**Step 2 — Set up the date column**
1. In the **Power Query Editor**, select the `ORDERDATE` column
2. Change its data type to **Date**
3. Click **Close & Apply**

**Step 3 — Create a key measure**

In the **Modeling** tab, create a new measure:
```dax
Total Revenue = SUM(sales_dashboard_data[SALES])
```

You can add more measures as needed:
```dax
Total Orders      = DISTINCTCOUNT(sales_dashboard_data[ORDERDATE])
Avg Order Value   = DIVIDE([Total Revenue], [Total Orders])
```

**Step 4 — Build the recommended visuals**

| # | Visual Type | Fields | Purpose |
|---|-------------|--------|---------|
| 1 | **Card** | `Total Revenue` measure | KPI — total revenue at a glance |
| 2 | **Clustered Bar Chart** | Axis: `PRODUCTLINE` · Values: `Total Revenue` | Sales by product line |
| 3 | **Filled Map** | Location: `COUNTRY` · Values: `Total Revenue` | Geographic sales distribution |
| 4 | **Line Chart** | X-axis: `ORDERDATE` · Values: `Total Revenue` | Monthly / yearly sales trend |
| 5 | **Table** | Columns: `CUSTOMERNAME`, `Total Revenue` | Top customers leaderboard |
| 6 | **Slicer** | `YEAR` | Filter all visuals by year |
| 7 | **Slicer** | `PRODUCTLINE` | Filter all visuals by product |

**Step 5 — Add slicers and cross-filter**

- Drag `YEAR`, `PRODUCTLINE`, and `TERRITORY` onto the canvas as **Slicer** visuals
- All other visuals will automatically cross-filter when a slicer value is selected

**Step 6 — Format and publish**
- Add a title text box: *"Sales Analytics Dashboard 2003–2005"*
- Apply a consistent color theme (e.g., **Midnight** or **Executive**)
- Save as `sales_dashboard.pbix`
- Optionally publish to **Power BI Service** for sharing

---

## Skills Demonstrated

- **Data Wrangling** — type conversion, null handling, feature engineering with Pandas
- **Exploratory Data Analysis** — groupby aggregations, ranking, trend analysis
- **Data Visualization** — bar, pie, line, and horizontal bar charts with Matplotlib & Seaborn
- **Business Storytelling** — translating numbers into actionable insights
- **BI Dataset Preparation** — exporting a clean, BI-ready CSV from Python
- **Power BI** — data import, DAX measures, interactive visuals, slicers

---

## License

This project is open-source and available under the [MIT License](LICENSE).

