# Sales Performance Dashboard - Database Structure

Database: SQLite

This document is generated from the SQLite database.
Primary-key columns are identified separately because SQLite PRAGMA
metadata may report notnull = 0 for primary-key declarations.

## Table: dim_customers

| Column | Data Type | Primary Key | Not Null |
|---|---|---|---|
| customer_id | TEXT | Yes | Yes (primary key) |
| customer_name | TEXT | No | Yes |
| segment | TEXT | No | Yes |
| city | TEXT | No | No |
| state | TEXT | No | No |
| region_id | TEXT | No | No |
| signup_date | TEXT | No | No |

### Foreign Keys

- `region_id` references `dim_regions.region_id`

### Indexes

No custom indexes.

## Table: dim_date

| Column | Data Type | Primary Key | Not Null |
|---|---|---|---|
| date_key | INTEGER | Yes | Yes (primary key) |
| full_date | TEXT | No | Yes |
| year | INTEGER | No | Yes |
| quarter | INTEGER | No | Yes |
| month | INTEGER | No | Yes |
| month_name | TEXT | No | Yes |
| day | INTEGER | No | Yes |
| day_name | TEXT | No | Yes |

### Foreign Keys

No foreign keys.

### Indexes

No custom indexes.

## Table: dim_products

| Column | Data Type | Primary Key | Not Null |
|---|---|---|---|
| product_id | TEXT | Yes | Yes (primary key) |
| product_name | TEXT | No | Yes |
| category | TEXT | No | Yes |
| subcategory | TEXT | No | No |
| unit_cost | REAL | No | Yes |
| list_price | REAL | No | Yes |

### Foreign Keys

No foreign keys.

### Indexes

No custom indexes.

## Table: dim_regions

| Column | Data Type | Primary Key | Not Null |
|---|---|---|---|
| region_id | TEXT | Yes | Yes (primary key) |
| region_name | TEXT | No | Yes |
| region_manager | TEXT | No | No |

### Foreign Keys

No foreign keys.

### Indexes

No custom indexes.

## Table: fact_returns

| Column | Data Type | Primary Key | Not Null |
|---|---|---|---|
| return_id | TEXT | Yes | Yes (primary key) |
| sales_id | TEXT | No | Yes |
| return_date | TEXT | No | Yes |
| return_date_key | INTEGER | No | Yes |
| return_quantity | INTEGER | No | Yes |
| return_reason | TEXT | No | No |
| refund_amount | REAL | No | Yes |

### Foreign Keys

- `return_date_key` references `dim_date.date_key`
- `sales_id` references `fact_sales.sales_id`

### Indexes

- `idx_returns_date`
- `idx_returns_sales`

## Table: fact_sales

| Column | Data Type | Primary Key | Not Null |
|---|---|---|---|
| sales_id | TEXT | Yes | Yes (primary key) |
| order_id | TEXT | No | Yes |
| order_date | TEXT | No | Yes |
| date_key | INTEGER | No | Yes |
| customer_id | TEXT | No | Yes |
| product_id | TEXT | No | Yes |
| region_id | TEXT | No | Yes |
| quantity | INTEGER | No | Yes |
| unit_price | REAL | No | Yes |
| discount_pct | REAL | No | Yes |
| payment_method | TEXT | No | No |

### Foreign Keys

- `region_id` references `dim_regions.region_id`
- `product_id` references `dim_products.product_id`
- `customer_id` references `dim_customers.customer_id`
- `date_key` references `dim_date.date_key`

### Indexes

- `idx_sales_date`
- `idx_sales_region`
- `idx_sales_product`
- `idx_sales_customer`
