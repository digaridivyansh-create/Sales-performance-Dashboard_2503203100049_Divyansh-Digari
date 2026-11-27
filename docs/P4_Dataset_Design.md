**P4 – Dataset Design and Description**

**Project Title: Sales Performance Dashboard**

**1. Introduction**

The Sales Performance Dashboard project uses a synthetic retail sales dataset designed to analyse the sales performance of a fictional retail company operating across different regions of India.

The dataset is generated using Python with a fixed random seed of 42 to ensure reproducibility. It contains fictional customer information, product details, regional information, sales transactions and product returns.

The dataset will be used for data cleaning, data analysis, database development and dashboard creation using Excel, Python and Power BI.

**2. Business Scenario**

The fictional retail company sells different categories of products across five regions of India: North, South, East, West and Central.

The company wants to understand its sales performance and identify business trends through data analysis and interactive dashboards.

The dataset will help answer the following business questions:

1.  What is the total sales revenue and total number of orders?

2.  How does sales performance change monthly and yearly?

3.  Which regions generate the highest sales revenue?

4.  Which product categories perform best?

5.  How do discounts and product returns affect sales performance?

**3. Dataset Overview**

The synthetic dataset consists of five CSV files containing customer, product, region, sales and return information.

| **S. No.** | **Dataset File** | **Description** | **Number of Records** |
|----|----|----|----|
| 1 | customers.csv | Customer information | 500 |
| 2 | products.csv | Product information | 60 |
| 3 | regions.csv | Regional information | 5 |
| 4 | sales.csv | Sales transaction details | 3,008 |
| 5 | returns.csv | Product return information | 300 |
|  | **Total** |  | **3,873** |

The sales dataset contains 3,000 originally generated sales records and 8 additional duplicate records introduced for data-cleaning practice.

**4. Dataset Structure and Column Description**

**4.1 Customers Dataset**

**File Name:** customers.csv

This dataset contains information about fictional customers.

| **Column Name** | **Data Type** | **Description** |
|----|----|----|
| customer_id | String | Unique customer identification number |
| customer_name | String | Name of the customer |
| segment | String | Customer segment such as Consumer, Corporate or Small Business |
| city | String | Customer's city |
| state | String | Customer's state |
| region_id | String | Region identification number |
| signup_date | Date | Customer registration date |

**4.2 Products Dataset**

**File Name:** products.csv

This dataset contains information about the products sold by the company.

| **Column Name** | **Data Type** | **Description**                       |
|-----------------|---------------|---------------------------------------|
| product_id      | String        | Unique product identification number  |
| product_name    | String        | Name of the product                   |
| category        | String        | Main product category                 |
| subcategory     | String        | Product subcategory                   |
| unit_cost       | Decimal       | Cost of purchasing one unit           |
| list_price      | Decimal       | Standard selling price of the product |

**4.3 Regions Dataset**

**File Name:** regions.csv

This dataset contains information about the company's sales regions.

| **Column Name** | **Data Type** | **Description**                     |
|-----------------|---------------|-------------------------------------|
| region_id       | String        | Unique region identification number |
| region_name     | String        | Name of the region                  |
| region_manager  | String        | Name of the regional manager        |

The five regions included in the dataset are North, South, East, West and Central.

**4.4 Sales Dataset**

**File Name:** sales.csv

This is the main transaction dataset containing individual product sales records.

| **Column Name** | **Data Type** | **Description**                              |
|-----------------|---------------|----------------------------------------------|
| sales_id        | String        | Unique sales-line identification number      |
| order_id        | String        | Order identification number                  |
| order_date      | Date          | Date on which the order was placed           |
| customer_id     | String        | Customer identification number               |
| product_id      | String        | Product identification number                |
| region_id       | String        | Region identification number                 |
| quantity        | Integer       | Number of units sold                         |
| unit_price      | Decimal       | Selling price per unit                       |
| discount_pct    | Decimal       | Discount percentage represented as a decimal |
| payment_method  | String        | Payment method used by the customer          |

Each sales record represents one product line in an order. A single order may contain multiple product lines.

**4.5 Returns Dataset**

**File Name:** returns.csv

This dataset contains information about returned products and refunds.

| **Column Name** | **Data Type** | **Description**                        |
|-----------------|---------------|----------------------------------------|
| return_id       | String        | Unique return identification number    |
| sales_id        | String        | Reference to the original sales record |
| return_date     | Date          | Date on which the product was returned |
| return_quantity | Integer       | Number of units returned               |
| return_reason   | String        | Reason for returning the product       |
| refund_amount   | Decimal       | Amount refunded to the customer in INR |

**5. Data Quality Issues**

To demonstrate the data-cleaning process, certain data-quality issues have been intentionally introduced into the synthetic sales dataset.

The issues were verified after generating the CSV files.

| **S. No.** | **Data Quality Issue** | **Number of Affected Rows** | **Proposed Cleaning Method** |
|----|----|----|----|
| 1 | Duplicate sales records | 8 | Identify and remove exact duplicate records |
| 2 | Missing region IDs | 10 | Recover the region using the corresponding customer record wherever possible |
| 3 | Invalid sales quantities | 6 | Identify and quarantine zero or negative quantities |
| 4 | Discounts above 50% | 8 | Flag and investigate unusually high discounts |

The return-reference validation found zero return records without a matching sales ID.

Invalid records will not be silently deleted. The data-cleaning process will maintain a separate record of affected rows and the cleaning rules applied.

**6. Dataset Assumptions**

The following assumptions are considered while designing the synthetic dataset:

1.  All monetary values are represented in Indian Rupees (INR).

2.  The sales transaction period is from 1 January 2024 to 31 December 2025.

3.  All customer names, products and transactions are fictional.

4.  The dataset is generated using Python with a fixed random seed of 42.

5.  Each sales record represents one product line in an order.

6.  An order may contain multiple sales records.

7.  Every return record refers to an original sales-line identification number.

8.  Return dates may extend beyond the sales transaction period because products can be returned after their original purchase date.

9.  Revenue, discount amount and net sales will be calculated during the analysis process.

10. The raw dataset will be preserved separately from the cleaned dataset.

**7. Tools and Technologies**

The following tools and technologies will be used in the project:

| **Tool / Technology** | **Purpose** |
|----|----|
| Python | Synthetic dataset generation and data cleaning |
| Pandas | Data manipulation and analysis |
| Excel | Initial data inspection and analysis |
| Power BI | Interactive dashboard development |
| SQLite | Database storage and SQL queries |
| Google Colab / Jupyter Notebook | Python-based data analysis |

**8. Dataset Storage and Organization**

The generated CSV files are stored in the project's data/raw/ directory.

The project follows the folder organization below:

data/

│

├── raw/

│ ├── customers.csv

│ ├── products.csv

│ ├── regions.csv

│ ├── sales.csv

│ └── returns.csv

│

├── clean/

│

└── sample/

The Python generator is maintained in:

python/generate_data.py

The fixed random seed ensures that the synthetic dataset can be regenerated consistently.

**9. Conclusion**

The synthetic dataset contains 3,873 records distributed across five CSV files. It provides information about customers, products, regions, sales transactions and product returns.

The dataset includes intentionally introduced data-quality issues to demonstrate data cleaning and validation techniques.

It will serve as the foundation for the next stages of the Sales Performance Dashboard project, including data dictionary preparation, data cleaning, database design, SQL analysis, KPI calculation and interactive dashboard development.
