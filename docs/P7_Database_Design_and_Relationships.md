**P7 – DATABASE DESIGN AND RELATIONSHIPS**

**1. Database Overview**

The Sales Performance Dashboard uses SQLite as its relational database
management system.

The database follows a star-schema-inspired design consisting of
dimension tables and fact tables. This structure supports efficient data
storage, retrieval, reporting and analytical queries.

The database is designed using the five cleaned datasets: customers,
products, regions, sales and returns. An additional date dimension is
included to support time-based analysis.

**2. Dimension Tables**

Dimension tables store descriptive information used to analyze sales and
return transactions.

| **Table Name** | **Primary Key** | **Purpose** |
|----|----|----|
| dim_customers | customer_id | Stores customer details, segment, city and state |
| dim_products | product_id | Stores product names, categories, subcategories and prices |
| dim_regions | region_id | Stores regional names and manager information |
| dim_date | date_key | Stores calendar details such as year, quarter, month and day |

**3. Fact Tables**

Fact tables store measurable business transactions and connect to the
relevant dimension tables.

| **Table Name** | **Primary Key** | **Purpose** |
|----|----|----|
| fact_sales | sales_id | Stores sales transaction details, quantities, prices and discounts |
| fact_returns | return_id | Stores product return details, quantities, reasons and refund amounts |

**4. Database Relationships**

The database uses the following relationships:

1.  One customer can have many sales records.

2.  One product can appear in many sales records.

3.  One region can have many sales records.

4.  One date can be associated with many sales records.

5.  One sales record can have zero, one or multiple return records.

6.  One date can be associated with multiple return records.

7.  One region can be associated with many customers.

**Relationship Summary**

| **Parent Table** | **Child Table** | **Relationship** |
|------------------|-----------------|------------------|
| dim_customers    | fact_sales      | One-to-Many      |
| dim_products     | fact_sales      | One-to-Many      |
| dim_regions      | fact_sales      | One-to-Many      |
| dim_date         | fact_sales      | One-to-Many      |
| fact_sales       | fact_returns    | One-to-Many      |
| dim_date         | fact_returns    | One-to-Many      |
| dim_regions      | dim_customers   | One-to-Many      |

**5. Grain of Fact Tables**

**5.1 Fact Sales**

One row in the fact_sales table represents one product line in a sales
transaction.

The order_id can appear more than once because a single customer order
may contain multiple products.

The sales_id uniquely identifies each sales record.

**5.2 Fact Returns**

One row in the fact_returns table represents one return transaction
associated with an original sales record.

A sales record may have zero, one or multiple return records. The
sales_id foreign key connects each return to its original sale.

**6. Business Rules and Data Constraints**

The following business rules are applied in the database:

1.  sales_id uniquely identifies each sales record.

2.  return_id uniquely identifies each return record.

3.  All sales must reference valid customers, products, regions and
    dates.

4.  All returns must reference an existing sales record and a valid
    return date.

5.  Sales quantity and return quantity must be greater than zero.

6.  Unit prices, product costs and refund amounts cannot be negative.

7.  Discount percentage is stored as a decimal value. For example, 0.10
    represents a 10% discount.

8.  Foreign-key constraints maintain relationships between related
    tables.

9.  Primary-key constraints prevent duplicate record identifiers.

10. CHECK constraints validate important numeric values.

**7. Database Technology**

SQLite is used for the implementation of the database because it is
lightweight, file-based and suitable for academic data analytics
projects.

Oracle SQL is considered for portability and comparison. Differences in
data types, date handling, auto-generated keys, identity columns and
other SQL features will be documented separately.

**8. Expected Outcome**

The database design provides a structured foundation for loading cleaned
datasets and performing analytical queries.

It supports sales performance analysis by customer, product, region and
date. It also enables return analysis by linking return transactions to
their original sales records.

The completed database will be used in the next project stage for data
loading, SQL querying and business analysis.
