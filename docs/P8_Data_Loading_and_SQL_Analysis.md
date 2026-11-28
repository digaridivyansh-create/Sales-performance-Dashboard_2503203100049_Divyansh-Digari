**P8 – Data Loading and SQL Analysis**

**1. Introduction**

The purpose of P8 is to load the cleaned datasets into the SQLite database designed in P7 and perform SQL-based analysis to evaluate the sales performance of the fictional retail company.

The cleaned CSV files were imported into the database using Python. SQL queries were then executed to analyse sales trends, revenue, profit, regional performance, product performance, customer behaviour, payment methods, discounts and product returns.

**2. Tools and Technologies Used**

- Python – database loading, validation and export automation

- SQLite – relational database management

- SQL – data analysis and reporting

- CSV files – source datasets and exported query results

- Visual Studio Code – development environment

**3. Source Datasets**

Five cleaned CSV datasets were used for database loading.

| **Dataset** | **Records** |
|-------------|-------------|
| Customers   | 500         |
| Products    | 60          |
| Regions     | 5           |
| Sales       | 2,994       |
| Returns     | 300         |
| **Total**   | **3,859**   |

The datasets were stored in the data/clean/ directory.

**4. Database Loading Process**

The Python script python/database_loader.py was used to load the cleaned CSV datasets into the SQLite database.

The loading process included:

1.  Reading the five cleaned CSV files.

2.  Checking the expected source record counts.

3.  Creating and populating the date dimension using order dates and return dates.

4.  Enabling foreign-key constraints.

5.  Loading dimension tables before fact tables.

6.  Inserting sales and return records into their respective fact tables.

7.  Checking database record counts and integrity.

8.  Committing the transaction after successful validation.

The database was loaded successfully.

**5. Database Loading Results**

The following record counts were verified after loading.

| **Database Table** | **Loaded Records** |
|--------------------|--------------------|
| dim_regions        | 5                  |
| dim_customers      | 500                |
| dim_products       | 60                 |
| fact_sales         | 2,994              |
| fact_returns       | 300                |
| dim_date           | 729                |
| **Total**          | **4,328**          |

The date dimension contains 729 unique dates used by the sales and returns records.

**6. Data Validation**

A separate Python script, python/validate_p8.py, was created to perform database validation.

The following nine checks were executed:

1.  Duplicate sales IDs.

2.  Duplicate return IDs.

3.  Sales date-key mismatches.

4.  Return date-key mismatches.

5.  Returns exceeding sold quantity.

6.  Invalid sales quantities.

7.  Invalid return quantities.

8.  Foreign-key integrity.

9.  Database integrity.

All nine validation checks passed.

The foreign-key check reported zero violations, and SQLite returned ok for the database integrity check.

**Validation result: PASSED**

**7. SQL Analysis**

Twelve SQL queries were written in sql/queries.sql and executed against the SQLite database.

The analysis covered the following areas:

| **Query** | **Analysis**                      |
|-----------|-----------------------------------|
| 1         | Overall sales performance         |
| 2         | Monthly sales and profit trend    |
| 3         | Region-wise performance           |
| 4         | Product and category performance  |
| 5         | Top 10 customers                  |
| 6         | Return analysis by reason         |
| 7         | Payment method performance        |
| 8         | Discount band analysis            |
| 9         | Return performance by month       |
| 10        | Customer segment performance      |
| 11        | Overall return summary            |
| 12        | Sales records with return details |

The queries were executed successfully, and their results were exported into CSV files.

**8. Overall Sales Performance**

The overall sales analysis produced the following results:

| **Metric**                   | **Result**       |
|------------------------------|------------------|
| Total sales records          | 2,994            |
| Distinct orders              | 1,438            |
| Units sold                   | 13,412           |
| Revenue before discount      | ₹24,80,99,361.80 |
| Discounted revenue           | ₹21,10,02,991.65 |
| Estimated cost of goods sold | ₹15,43,69,940.35 |
| Estimated gross profit       | ₹5,66,33,051.30  |
| Gross profit margin          | 26.84%           |

The company generated discounted revenue of approximately ₹21.10 crore from 2,994 sales records.

Estimated gross profit was approximately ₹5.66 crore, with a gross profit margin of 26.84%.

The gross profit calculation is based on discounted sales revenue minus estimated cost of goods sold. It does not include returns, operating expenses, taxes or other business costs. Therefore, it should not be interpreted as net profit.

**9. Regional and Customer Analysis**

The regional analysis identified Central as the highest-revenue region, generating discounted revenue of ₹4,91,94,433.48.

The customer segment analysis showed that Corporate customers generated the highest discounted revenue of ₹7,57,04,930.88.

The top customer by discounted revenue was Meera Reddy (Customer ID: CUST0488), with revenue of ₹11,02,749.87.

These results help identify important customer groups and regional sales contributions.

**10. Product and Payment Analysis**

The product performance query analysed 60 products using units sold, orders, discounted revenue and estimated gross profit.

The payment method analysis identified Debit Card as the highest-revenue payment method, generating discounted revenue of ₹4,68,50,167.94.

The discount analysis grouped sales records into discount bands to examine the effect of discounts on sales performance. Eight sales records had discounts above 50% and had been flagged for review during the data preprocessing stage.

**11. Returns Analysis**

The returns analysis produced the following results:

| **Metric**                 | **Result**      |
|----------------------------|-----------------|
| Return transactions        | 300             |
| Sales records with returns | 300             |
| Units returned             | 793             |
| Total refund amount        | ₹1,13,69,430.53 |

The highest return reason was Late Delivery, with 71 return transactions and total refunds of ₹27,58,331.40.

Return records were also analysed by month to understand return patterns over time.

The return analysis uses the actual return dates, which may extend beyond the sales reporting period.

**12. SQL Result Export**

The Python script python/export_sql_results.py was used to export the results of all 12 SQL queries.

The exported files were saved in:

reports/sql_results/

The following files were generated:

- query_01_results.csv

- query_02_results.csv

- query_03_results.csv

- query_04_results.csv

- query_05_results.csv

- query_06_results.csv

- query_07_results.csv

- query_08_results.csv

- query_09_results.csv

- query_10_results.csv

- query_11_results.csv

- query_12_results.csv

All 12 files were verified to exist and were non-empty. Their columns and result counts were checked. The exports contained the expected records, including 2,994 rows in the detailed sales and returns result.

**13. Conclusion**

The P8 data loading and SQL analysis process was completed successfully.

All five cleaned datasets were loaded into the SQLite database, and the date dimension was populated with 729 records. Database integrity and foreign-key checks passed.

Twelve SQL queries were executed successfully to analyse overall sales, monthly trends, regional performance, products, customers, payment methods, discounts and returns.

All query results were exported into CSV files and verified.

The analysis provides useful information about revenue, estimated gross profit, customer segments, regional contributions and product returns. These results can be used in the next stage of the project to develop a Sales Performance Dashboard.

**14. Files and Scripts Used**

| **File or Folder**           | **Purpose**                          |
|------------------------------|--------------------------------------|
| python/database_loader.py    | Loads cleaned CSV files into SQLite  |
| python/validate_p8.py        | Performs database validation         |
| python/export_sql_results.py | Exports SQL query results            |
| sql/queries.sql              | Contains the 12 SQL analysis queries |
| database/sales_dashboard.db  | SQLite database                      |
| data/clean/                  | Cleaned source datasets              |
| reports/sql_results/         | Exported SQL query results           |

**Final Status: P8 – Data Loading and SQL Analysis Completed Successfully.**
