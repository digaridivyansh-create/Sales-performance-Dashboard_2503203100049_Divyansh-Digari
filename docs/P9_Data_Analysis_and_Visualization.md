**P9 –** **DATA ANALYSIS AND VISUALIZATION**

**1. Introduction**

The ninth phase of the Sales Performance Dashboard project focuses on
analyzing the cleaned sales data and presenting meaningful business
information through Key Performance Indicators (KPIs) and
visualizations.

Python was used to calculate sales and return-related metrics, identify
trends, compare business performance, and generate charts. The analysis
uses the cleaned datasets prepared during P6 and the same business
calculations verified through the SQL analysis completed in P8.

**2. Objectives**

- Calculate important sales and business performance KPIs.

- Analyze monthly revenue and estimated gross profit.

- Compare sales performance across regions and product categories.

- Identify top-performing products and customers.

- Analyze payment methods and product return reasons.

- Generate different types of charts to communicate business insights.

- Export KPI results in JSON format for further use in the dashboard.

**3. Tools and Technologies Used**

| **Tool / Technology** | **Purpose** |
|----|----|
| Python 3.13.14 | Data analysis and calculations |
| CSV module | Reading cleaned CSV datasets |
| JSON module | Exporting KPI results |
| Plotly Graph Objects | Creating chart figures |
| Kaleido | Exporting charts as PNG images |
| PowerShell | Running and verifying Python scripts |
| SQLite | Reference for validating KPI calculations against P8 |

**Note:** Python's built-in CSV, JSON, collections and pathlib modules
were used for data processing. Plotly Graph Objects was used for chart
generation.

**4. Dataset Used**

The analysis uses the cleaned datasets stored in the data/clean/
directory.

| **Dataset** | **Records** |
|-------------|-------------|
| Customers   | 500         |
| Products    | 60          |
| Regions     | 5           |
| Sales       | 2,994       |
| Returns     | 300         |

The sales dataset contains 2,994 cleaned sales records after duplicate
removal and data validation during P6.

**5. Implementation and Python Modules**

The analysis functionality was organized into separate Python modules
inside the analytics/ directory.

**5.1 calculate_kpis.py**

This module reads the cleaned CSV datasets and calculates important
business performance indicators.

Its responsibilities include:

- Calculating total revenue, orders and units sold.

- Calculating estimated cost of goods sold.

- Calculating estimated gross profit and gross profit margin.

- Calculating return transactions, returned units and refund amounts.

- Grouping sales data by month, region, category, product, customer and
  payment method.

- Grouping return data by return reason.

**5.2 visualization.py**

This module generates the 13 charts using Plotly Graph Objects.

It includes functions for creating bar charts and saving chart images in
PNG format.

**5.3 analysis.py**

This is the main execution module. It coordinates the analysis process
by:

1.  Loading and calculating KPI data.

2.  Saving KPI results to reports/kpis.json.

3.  Generating all 13 charts.

4.  Saving chart images in reports/charts/.

5.  Copying the generated charts into analytics/charts/.

6.  Displaying the KPI results in the terminal.

**5.4 __init__.py**

This file identifies the analytics directory as a Python package. It is
intentionally kept empty.

**6. Key Performance Indicators (KPIs)**

The following KPIs were calculated from the cleaned sales and returns
datasets.

| **KPI**                      | **Result**       |
|------------------------------|------------------|
| Total Sales Records          | 2,994            |
| Total Revenue                | ₹21,10,02,991.65 |
| Total Orders                 | 1,438            |
| Total Units Sold             | 13,412           |
| Estimated Cost of Goods Sold | ₹15,43,69,940.35 |
| Estimated Gross Profit       | ₹5,66,33,051.30  |
| Gross Profit Margin          | 26.84%           |
| Total Return Transactions    | 300              |
| Total Units Returned         | 793              |
| Total Refund Amount          | ₹1,13,69,430.53  |
| Return Rate                  | 5.91%            |

**6.1 KPI Calculation Formulas**

**Revenue**

Revenue is calculated after applying the discount:

Revenue = Quantity × Unit Price × (1 − Discount Percentage)

**Cost of Goods Sold (COGS)**

COGS = Quantity × Unit Cost

**Estimated Gross Profit**

Estimated Gross Profit = Discounted Revenue − COGS

**Gross Profit Margin**

Gross Profit Margin (%) = (Estimated Gross Profit ÷ Discounted Revenue)
× 100

**Return Rate**

Return Rate (%) = (Total Units Returned ÷ Total Units Sold) × 100

The estimated gross profit does not deduct operating expenses, taxes or
other business expenses. Therefore, it should not be interpreted as net
profit.

**7. Data Visualizations**

A total of 13 charts were generated to analyze different aspects of
sales performance.

| **No.** | **Chart Name** | **Purpose** |
|----|----|----|
| 1 | Monthly Revenue Trend | Shows revenue movement over time. |
| 2 | Monthly Gross Profit | Compares estimated gross profit across months. |
| 3 | Sales by Region | Compares revenue generated by different regions. |
| 4 | Sales by Category | Shows revenue contribution from product categories. |
| 5 | Top 10 Products | Identifies the top ten products by revenue. |
| 6 | Top 10 Customers | Identifies the top ten customers by revenue. |
| 7 | Revenue by Payment Method | Compares revenue across payment methods. |
| 8 | Returns by Reason | Shows the distribution of product returns by reason. |
| 9 | Monthly Revenue Region Heatmap | Compares monthly revenue across regions using color intensity. |
| 10 | Revenue Share Category Pie Chart | Displays each product category's share of total revenue. |
| 11 | Order Value Histogram | Shows the distribution of order values. |
| 12 | Order Value KDE Density Plot | Shows a smoothed density estimate of order values. |
| 13 | Sales Quantity vs Revenue Scatterplot | Examines the relationship between quantity and discounted revenue, with discount percentage represented by marker color. |

**8. Important Business Observations**

The calculated results provide the following observations:

1.  The dataset contains 2,994 cleaned sales records across 1,438
    distinct orders.

2.  Total discounted revenue is ₹21,10,02,991.65.

3.  Estimated gross profit is ₹5,66,33,051.30, with a gross profit
    margin of 26.84%.

4.  A total of 13,412 units were sold.

5.  There were 300 return transactions involving 793 returned units.

6.  The return rate, calculated using returned units divided by units
    sold, is 5.91%.

7.  The charts provide additional comparisons of revenue by month,
    region, product category, customer and payment method.

**9. Output Files and Folder Structure**

The P9 analysis generated the following outputs:

**KPI output:**

reports/kpis.json

**Charts output:**

reports/charts/

**Additional chart copies:**

analytics/charts/

**Python modules:**

analytics/

│

├── analysis.py

├── calculate_kpis.py

├── visualization.py

├── \_\_init\_\_.py

│

└── charts/

├── 01_monthly_revenue_trend.png

├── 02_monthly_gross_profit.png

├── 03_sales_by_region.png

├── 04_sales_by_category.png

├── 05_top_10_products.png

├── 06_top_10_customers.png

├── 07_revenue_by_payment_method.png

├── 08_returns_by_reason.png

├── 09_monthly_revenue_region_heatmap.png

├── 10_revenue_share_category_pie.png

├── 11_order_value_histogram.png

├── 12_order_value_kde_density.png

└── 13_sales_quantity_revenue_scatterplot.png

**10. Execution Procedure**

The analysis was executed from the project root directory using the
following command:

python -m analytics.analysis

The script successfully calculated the KPIs, generated the 13 chart
images, saved the KPI JSON file and copied the charts into the analytics
output directory.

**11. Testing and Validation**

The following checks were completed:

| **Test**                                       | **Result**             |
|------------------------------------------------|------------------------|
| Python analytics modules compilation           | Passed                 |
| Main analysis execution                        | Passed                 |
| KPI calculation comparison with P8 SQL results | Passed                 |
| KPI JSON file generation                       | Passed                 |
| Chart generation                               | 13 out of 13 generated |
| Chart copies in analytics directory            | 13 out of 13 present   |
| Visual inspection of generated charts          | Passed                 |

The calculated KPI values matched the corresponding results obtained
during P8 SQL analysis.

The chart images were also opened and visually inspected. The charts
displayed correctly and were readable.

**12. Conclusion**

The P9 phase successfully completed the analysis and visualization of
the cleaned sales data. Important business KPIs were calculated, and 13
charts were generated to represent sales trends, regional performance,
product performance, customer contribution, payment methods and returns.

The KPI results were exported into JSON format, and the generated charts
were saved in the project output directories.

The successful comparison of KPI results with P8 SQL analysis confirms
consistency between the Python-based calculations and the database
analysis.

**P9 – Data Analysis and Visualization was completed successfully.**
