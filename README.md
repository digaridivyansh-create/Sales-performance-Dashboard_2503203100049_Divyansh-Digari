# Sales Performance Dashboard

**A Data Analytics and Business Intelligence Project using Python, SQL, Power BI, and Streamlit**

This project focuses on analyzing sales performance, customer behavior, product performance, regional sales, profitability, returns, and discount patterns. It transforms raw sales data into meaningful business insights through data cleaning, database design, SQL analysis, Python visualization, and interactive Power BI dashboards.

---

## Project Overview

The Sales Performance Dashboard is an end-to-end data analytics project developed to demonstrate the complete analytics workflow, from raw data generation and preparation to database management, business analysis, and interactive reporting.

The project includes:

- Synthetic sales dataset generation
- Data cleaning and preprocessing
- Data quality validation
- Relational database creation using SQLite
- SQL-based business analysis
- Python-based KPI calculations and visualizations
- Exploratory analysis using Jupyter Notebook
- Interactive dashboard development using Streamlit
- Interactive business intelligence reporting using Power BI

## Project Objectives

1. Analyze overall sales performance and revenue trends.
2. Measure order volume, units sold, estimated costs, and profitability.
3. Identify high-performing products and product categories.
4. Compare sales performance across different regions.
5. Analyze customer purchasing patterns and customer segments.
6. Understand product returns and refund patterns.
7. Evaluate the impact of discounts on revenue.
8. Present business insights through interactive dashboards and visualizations.

## Tools and Technologies

| Technology | Purpose |
|---|---|
| Python | Data generation, cleaning, analysis, and automation |
| SQLite | Relational database and data storage |
| SQL | Data querying and business analysis |
| Power BI | Interactive business intelligence dashboards |
| DAX | Measures, calculated columns, and analytical calculations |
| Power Query | Data transformation and preparation |
| Streamlit | Interactive Python dashboard |
| Plotly | Interactive data visualizations |
| Jupyter Notebook | Exploratory data analysis |
| Pandoc | Markdown and document conversion |
| Git and GitHub | Version control and project hosting |

## Project Workflow

The project was developed through the following stages:

### P1 – Problem Statement
Defined the business problem, project scope, and analytical objectives.

### P2 – Project Synopsis
Prepared the project overview, proposed approach, and expected outcomes.

### P3 – Software Requirements Specification
Documented the functional and technical requirements.

### P4 – Dataset Design
Designed and generated synthetic datasets for customers, products, regions, sales, and returns.

### P5 – Data Dictionary
Documented the dataset fields, descriptions, and data types.

### P6 – Data Cleaning and Preprocessing
Performed data cleaning and quality checks, including:
- Duplicate record removal
- Missing region value recovery
- Invalid quantity identification and quarantine
- High-discount record review
- Data consistency checks

### P7 – Database Design
Designed a relational SQLite database using a dimensional model with fact and dimension tables.

### P8 – Data Loading and SQL Analysis
Loaded the cleaned datasets into the database and performed SQL-based business analysis using analytical queries.

### P9 – Data Analysis and Visualization
Calculated business KPIs and created visualizations using Python and Plotly.

### P10 – Exploratory Data Analysis
Developed a Jupyter Notebook for detailed sales analysis and exploratory visualization.

### P11 – Streamlit Dashboard
Developed an interactive web dashboard using Streamlit and Plotly.

### P12 – Power BI Data Model
Imported the cleaned datasets, created relationships, configured a date table, and developed DAX measures.

### P13 – Power BI Dashboard
Created three interactive report pages covering sales overview, regional and product analysis, and returns and discounts analysis.

---

## Dataset Description

The project uses five primary datasets.

| Dataset | Description |
|---|---|
| Customers | Customer information, segments, cities, states, and regions |
| Products | Product names, categories, subcategories, costs, and list prices |
| Regions | Regional information and region managers |
| Sales | Order details, dates, products, quantities, prices, and discounts |
| Returns | Return transactions, return dates, quantities, reasons, and refunds |

### Data Preparation

The cleaned datasets contain:

| Dataset | Cleaned Records |
|---|---:|
| Customers | 500 |
| Products | 60 |
| Regions | 5 |
| Sales | 2,994 |
| Returns | 300 |

Data quality issues were handled through cleaning, validation, review, and quarantine files.

The raw, cleaned, and sample datasets are maintained separately in the `data` directory.

---

## Database Design

The project uses SQLite for structured data storage.

The database follows a dimensional model consisting of four dimension tables and two fact tables.

### Database Tables

**Dimension Tables**
- `dim_customers`
- `dim_products`
- `dim_regions`
- `dim_date`

**Fact Tables**
- `fact_sales`
- `fact_returns`

The database includes primary keys, foreign key relationships, and indexes to support structured queries and analytical reporting.

**Database file:** `database/sales_dashboard.db`

---

## SQL Analysis

SQL was used to perform business analysis and extract meaningful information from the database.

The analysis includes:

- Overall sales performance
- Revenue analysis
- Regional sales performance
- Product and category performance
- Top-performing products
- Top customers
- Payment method analysis
- Monthly sales trends
- Returns analysis
- Discount-related analysis

The SQL scripts and query documentation are available in the `sql` directory.

---

## Python Analysis and Visualization

Python was used for data preparation, KPI calculations, and visualization.

The project uses Plotly to create interactive charts and visual representations of business performance.

The analytical visualizations include:

1. Monthly Revenue Trend
2. Monthly Gross Profit
3. Sales by Region
4. Sales by Category
5. Top 10 Products
6. Top 10 Customers
7. Revenue by Payment Method
8. Returns by Reason
9. Monthly Revenue by Region
10. Revenue Share by Category
11. Order Value Histogram
12. Order Value Distribution
13. Sales Quantity and Revenue Relationship

The generated charts and analytical outputs are available in the `analytics` and `reports` directories.

---

## Power BI Dashboard

The Power BI dashboard is one of the major deliverables of this project. It contains three interactive report pages designed to provide a comprehensive view of sales and business performance.

**Power BI project file:** `powerbi/Sales_Performance_Dashboard.pbix`

### 1. Sales Performance Overview

This page provides an overall summary of business performance.

**Key Performance Indicators:**
- Total Revenue
- Total Orders
- Units Sold
- Estimated Gross Profit
- Gross Profit Margin

**Visualizations:**
- Monthly Revenue Trend
- Revenue by Region
- Revenue by Category

**Interactive Filters:**
- Year
- Region
- Category
- Customer Segment
- Payment Method

![Sales Performance Overview](powerbi/Page1_Sales_Overview.png)

### 2. Region and Product Analysis

This page focuses on regional performance, product performance, and customer contribution.

**Visualizations:**
- Revenue by Region
- Top 10 Products by Revenue
- Top 10 Customers by Revenue
- Region and Category Performance Matrix
- Monthly Revenue by Region
- Regional Sales Performance Map of India

**Interactive Filters:**
- Year
- Region
- Category
- Customer Segment

![Region and Product Analysis](powerbi/Page2_Region_Product_Analysis.png)

Additional regional analysis:

![Regional Sales Map and Analysis](powerbi/Page2_Region_Product_Analysis_Part2.png)

### 3. Returns and Discounts Analysis

This page analyzes returned products, refunds, return reasons, and discount-related revenue.

**Key Performance Indicators:**
- Return Transactions
- Units Returned
- Total Refunds
- Return Rate

**Visualizations:**
- Returns by Reason
- Refunds by Return Date
- Revenue by Discount Band
- Category-wise Returns
- Return Distribution by Reason

**Interactive Filters:**
- Return Date
- Region
- Category
- Discount Band
- Return Reason

![Returns and Discounts Analysis](powerbi/Page3_Returns_Discounts_Analysis_Part1.png)

Additional returns and discount analysis:

![Returns and Discounts Additional Analysis](powerbi/Page3_Returns_Discounts_Analysis_Part2.png)

---

## Power BI Data Model and DAX

The Power BI model connects the sales, customer, product, region, returns, and date tables.

The model includes:
- Relationships between fact and dimension tables
- A dedicated DateTable
- Active and inactive date relationships
- DAX measures for business KPIs
- A calculated Discount Band column

### Important DAX Measures

**Total Revenue**
```dax
Total Revenue =
SUMX(
    sales,
    sales[quantity] *
    sales[unit_price] *
    (1 - sales[discount_pct] / 100)
)
```

**Total Orders**
```dax
Total Orders =
DISTINCTCOUNT(sales[order_id])
```

**Units Sold**
```dax
Units Sold =
SUM(sales[quantity])
```

**Estimated COGS**
```dax
Estimated COGS =
SUMX(
    sales,
    sales[quantity] *
    RELATED(products[unit_cost])
)
```

**Estimated Gross Profit**
```dax
Estimated Gross Profit =
[Total Revenue] - [Estimated COGS]
```

**Gross Profit Margin**
```dax
Gross Profit Margin % =
DIVIDE(
    [Estimated Gross Profit],
    [Total Revenue],
    0
)
```

**Total Refunds**
```dax
Total Refunds =
SUM(returns[refund_amount])
```

**Return Rate**
```dax
Return Rate % =
DIVIDE(
    [Units Returned],
    [Units Sold],
    0
)
```

The complete DAX documentation is available in `powerbi/dax/dax_measures.md`.

Date table and relationship documentation are available in `powerbi/model/`.

---

## Streamlit Dashboard

The project also includes an interactive dashboard developed using Streamlit and Plotly.

**Application file:** `app/streamlit_app.py`

### Run the Streamlit Dashboard Locally

1. Clone the repository:

```bash
git clone https://github.com/digaridivyansh-create/Sales-performance-Dashboard_2503203100049_Divyansh-Digari.git
```

2. Open the project directory:

```bash
cd Sales-performance-Dashboard_2503203100049_Divyansh-Digari
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the dashboard:

```bash
streamlit run app/streamlit_app.py
```

The dashboard will open in your browser using the local Streamlit server address.

---

## Project Structure

```text
Sales-performance-Dashboard/
│
├── analytics/
│   ├── charts/
│   ├── analysis.py
│   ├── calculate_kpis.py
│   └── visualization.py
│
├── app/
│   └── streamlit_app.py
│
├── data/
│   ├── raw/
│   ├── clean/
│   └── sample/
│
├── database/
│   └── sales_dashboard.db
│
├── docs/
│   └── images/
│
├── notebooks/
│   └── P10_sales_analysis.ipynb
│
├── powerbi/
│   ├── dax/
│   ├── model/
│   ├── report_design/
│   ├── screenshots/
│   ├── Page1_Sales_Overview.png
│   ├── Page2_Region_Product_Analysis.png
│   ├── Page2_Region_Product_Analysis_Part2.png
│   ├── Page3_Returns_Discounts_Analysis_Part1.png
│   ├── Page3_Returns_Discounts_Analysis_Part2.png
│   ├── Power_BI_Project_Report.docx
│   ├── Power_BI_Project_Report.md
│   └── Sales_Performance_Dashboard.pbix
│
├── python/
│   ├── clean_data.py
│   ├── create_database.py
│   ├── database_loader.py
│   ├── generate_data.py
│   ├── analyze_kpis.py
│   └── validate_database.py
│
├── reports/
│   ├── charts/
│   ├── insights/
│   ├── sql_results/
│   ├── data_quality_log.csv
│   └── kpis.json
│
├── sql/
│   ├── schema.sql
│   ├── queries.sql
│   ├── database_structure.md
│   └── er_diagram.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Business Insights and Recommendations

The project supports business decision-making through the following analytical areas:

**Sales Performance**
- Monitor revenue and order trends over time.
- Compare performance across regions and product categories.
- Identify changes in sales performance through interactive filters.

**Product Performance**
- Identify top-performing products and categories.
- Compare revenue contributions across products.
- Use product performance to support inventory and sales planning.

**Customer Analysis**
- Identify high-revenue customers.
- Compare customer segment performance.
- Use customer purchasing patterns to support retention strategies.

**Returns and Discounts**
- Monitor return transactions and refund amounts.
- Identify common return reasons.
- Compare revenue across discount bands.
- Use return and discount analysis to support pricing and product-quality decisions.

These analyses can help management identify business opportunities, understand performance patterns, and make data-driven decisions.

---

## Project Deliverables

| Deliverable | Location |
|---|---|
| Project documentation | `docs/` |
| Raw and cleaned datasets | `data/` |
| SQLite database | `database/` |
| SQL scripts and queries | `sql/` |
| Python analysis scripts | `python/` and `analytics/` |
| Generated charts and insights | `reports/` and `analytics/charts/` |
| Jupyter Notebook | `notebooks/` |
| Streamlit application | `app/` |
| Power BI dashboard | `powerbi/Sales_Performance_Dashboard.pbix` |
| Power BI screenshots | `powerbi/` |
| Power BI project report | `powerbi/Power_BI_Project_Report.docx` |

## How to Explore the Project

- Open the `.pbix` file in Microsoft Power BI Desktop to explore the interactive report.
- View the screenshots above for a preview of the Power BI dashboard.
- Run the Streamlit application to explore the Python dashboard.
- Open the Jupyter Notebook for exploratory data analysis.
- Explore the SQL scripts for database queries and business analysis.
- Review the project documents for methodology and implementation details.

## Conclusion

The Sales Performance Dashboard demonstrates an end-to-end data analytics workflow by combining Python, SQL, SQLite, Power BI, Streamlit, and data visualization.

It transforms raw sales data into structured information and interactive dashboards, helping users understand sales performance, profitability, regional trends, product performance, customer behavior, returns, and discounts.

The project showcases practical skills in data cleaning, database design, SQL querying, Python programming, DAX, business intelligence, data visualization, and analytical reporting.

---

**Project:** Sales Performance Dashboard  
**Repository:** [Sales Performance Dashboard on GitHub](https://github.com/digaridivyansh-create/Sales-performance-Dashboard_2503203100049_Divyansh-Digari)
