**P5 – DATA DICTIONARY**

**Project Title:** Sales Performance Dashboard\
**Project:** B.Tech – Second Year\
**Dataset Type:** Synthetic Retail Sales Dataset\
**Currency:** Indian Rupees (INR)

**1. Introduction**

A data dictionary is a document that describes the structure, meaning, data types and constraints of the columns used in a dataset.

The purpose of this data dictionary is to provide a clear understanding of the five CSV files used in the Sales Performance Dashboard project.

The five datasets are:

1.  customers.csv

2.  products.csv

3.  regions.csv

4.  sales.csv

5.  returns.csv

This document will act as a reference during data cleaning, database development, SQL queries, Python analysis and Power BI dashboard creation.

**2. Dataset Overview**

| **S. No.** | **Dataset Name** | **Number of Records** | **Purpose** |
|----|----|----|----|
| 1 | customers.csv | 500 | Stores customer information |
| 2 | products.csv | 60 | Stores product information |
| 3 | regions.csv | 5 | Stores regional information |
| 4 | sales.csv | 3,008 | Stores sales transaction details |
| 5 | returns.csv | 300 | Stores product return information |
|  | **Total** | **3,873** |  |

**3. Dataset Relationship Diagram**

The following diagram represents the logical relationships between the five datasets.

**Figure 1: Dataset Relationship Diagram**

CUSTOMERS

----------

PK customer_id

region_id

\|

\| 1

\|

\| Many

SALES

-----

PK sales_id

order_id

FK customer_id

FK product_id

FK region_id

\|

--------+--------

\| \|

\| Many \| Many

\| \|

PRODUCTS RETURNS

-------- -------

PK product_id PK return_id

FK sales_id

REGIONS

-------

PK region_id

\|

\| 1

\|

\| Many

CUSTOMERS and SALES

**Explanation of Relationships**

1.  One customer can have multiple sales records.

2.  One product can appear in multiple sales records.

3.  One region can be associated with multiple customers and sales records.

4.  One sales record may have one or more return records, depending on the return transactions.

5.  The sales table acts as the central transaction table connecting customers, products and regions.

Note: The diagram represents the intended logical relationships. Actual foreign-key integrity will be checked and enforced during the database development stage.

**4. Customers Dataset**

**File Name:** customers.csv

**Description:** This dataset contains information about the fictional customers of the retail company.

| **Column Name** | **Data Type** | **Key / Constraint** | **Description** |
|----|----|----|----|
| customer_id | String | Primary Key | Unique customer identification number |
| customer_name | String | Not Null | Name of the customer |
| segment | String | Not Null | Customer segment such as Consumer, Corporate or Small Business |
| city | String | Not Null | Customer's city |
| state | String | Not Null | Customer's state |
| region_id | String | Foreign Key | Identifies the region associated with the customer |
| signup_date | Date | Date format | Date on which the customer registered |

**Primary Key:** customer_id

**Foreign Key:** region_id references regions.region_id.

**5. Products Dataset**

**File Name:** products.csv

**Description:** This dataset stores information about the products sold by the company.

| **Column Name** | **Data Type** | **Key / Constraint** | **Description** |
|----|----|----|----|
| product_id | String | Primary Key | Unique product identification number |
| product_name | String | Not Null | Name of the product |
| category | String | Not Null | Main product category |
| subcategory | String | Not Null | Product subcategory |
| unit_cost | Decimal | Non-negative | Cost of purchasing one unit |
| list_price | Decimal | Non-negative | Standard selling price of the product |

**Primary Key:** product_id

**6. Regions Dataset**

**File Name:** regions.csv

**Description:** This dataset contains information about the five sales regions of the fictional retail company.

| **Column Name** | **Data Type** | **Key / Constraint** | **Description** |
|----|----|----|----|
| region_id | String | Primary Key | Unique region identification number |
| region_name | String | Not Null | Name of the region |
| region_manager | String | Not Null | Name of the regional manager |

**Primary Key:** region_id

**Regions Included:**

1.  North

2.  South

3.  East

4.  West

5.  Central

**7. Sales Dataset**

**File Name:** sales.csv

**Description:** This is the main transaction dataset. It contains individual product-line sales records generated during the synthetic sales period.

| **Column Name** | **Data Type** | **Key / Constraint** | **Description** |
|----|----|----|----|
| sales_id | String | Primary Key after duplicate cleaning | Unique sales-line identification number |
| order_id | String | Not Null | Identifies the customer order |
| order_date | Date | Valid date required | Date on which the order was placed |
| customer_id | String | Foreign Key | Identifies the customer |
| product_id | String | Foreign Key | Identifies the product |
| region_id | String | Foreign Key; may be missing in raw data | Identifies the sales region |
| quantity | Integer | Must be greater than zero in clean data | Number of units sold |
| unit_price | Decimal | Non-negative | Selling price per unit |
| discount_pct | Decimal | Percentage represented as a decimal | Discount applied to the product |
| payment_method | String | Not Null | Payment method used by the customer |

**Primary Key:** sales_id, after duplicate records have been handled.

**Foreign Keys:**

- customer_id references customers.customer_id.

- product_id references products.product_id.

- region_id references regions.region_id.

**Important Notes:**

1.  Each sales record represents one product line in an order.

2.  A single order may contain multiple sales records.

3.  The raw dataset contains eight exact duplicate rows.

4.  The raw dataset contains ten missing region IDs.

5.  Six records contain zero or negative quantities.

6.  Eight records contain discounts above 50%.

7.  These data-quality issues will be handled during the cleaning process.

**8. Returns Dataset**

**File Name:** returns.csv

**Description:** This dataset stores information about returned products and refunds.

| **Column Name** | **Data Type** | **Key / Constraint** | **Description** |
|----|----|----|----|
| return_id | String | Primary Key | Unique return identification number |
| sales_id | String | Foreign Key | References the original sales record |
| return_date | Date | Valid date required | Date on which the product was returned |
| return_quantity | Integer | Positive quantity expected | Number of units returned |
| return_reason | String | Not Null | Reason for returning the product |
| refund_amount | Decimal | Non-negative | Amount refunded to the customer in INR |

**Primary Key:** return_id

**Foreign Key:** sales_id references sales.sales_id.

**Important Note:** The return-reference validation found zero return records without a matching sales ID in the generated dataset.

**9. Primary Keys and Foreign Keys Summary**

| **Dataset**   | **Primary Key** | **Foreign Key**                    |
|---------------|-----------------|------------------------------------|
| customers.csv | customer_id     | region_id                          |
| products.csv  | product_id      | Not applicable                     |
| regions.csv   | region_id       | Not applicable                     |
| sales.csv     | sales_id        | customer_id, product_id, region_id |
| returns.csv   | return_id       | sales_id                           |

Primary keys uniquely identify records in a dataset. Foreign keys connect related datasets and help maintain referential integrity.

**10. Data Validation Rules**

The following validation rules will be considered during data cleaning and database development.

| **S. No.** | **Column / Dataset** | **Validation Rule** |
|----|----|----|
| 1 | customer_id | Must be unique and should not be missing |
| 2 | product_id | Must be unique and should not be missing |
| 3 | region_id | Must match a valid region record |
| 4 | sales_id | Must be unique after duplicate handling |
| 5 | order_date | Must contain a valid date |
| 6 | quantity | Must be greater than zero in cleaned sales data |
| 7 | discount_pct | Values above 50% must be flagged for investigation |
| 8 | unit_cost | Must be non-negative |
| 9 | list_price | Must be non-negative |
| 10 | return_quantity | Must be a positive quantity |
| 11 | refund_amount | Must be non-negative |
| 12 | returns.sales_id | Must reference an existing sales record |

These rules will help identify invalid values, missing information, duplicate records and incorrect relationships.

**11. Derived Business Metrics**

Some business metrics will be calculated during the analysis process rather than stored directly in the raw CSV files.

| **Metric**            | **Calculation / Description**     |
|-----------------------|-----------------------------------|
| Gross Sales           | Quantity × Unit Price             |
| Discount Amount       | Gross Sales × Discount Percentage |
| Net Sales             | Gross Sales − Discount Amount     |
| Total Orders          | Count of distinct order_id values |
| Total Quantity Sold   | Sum of sales quantity             |
| Total Returns         | Sum of return_quantity            |
| Total Refund Amount   | Sum of refund_amount              |
| Profit Before Returns | Net Sales − Product Cost          |
| Product Cost          | Quantity × Unit Cost              |

**Note:** Profit calculations will use the product cost information and will be treated as an analytical measure. Additional business expenses are not included in this calculation.

**12. Conclusion**

The data dictionary defines the structure, data types, keys, descriptions and validation rules of all five datasets used in the Sales Performance Dashboard project.

It provides a common reference for understanding the data and maintaining consistency during data cleaning, database design, SQL analysis, Python programming and Power BI dashboard development.

The next stage of the project will use this data dictionary to perform data cleaning and prepare the cleaned datasets for further analysis.
