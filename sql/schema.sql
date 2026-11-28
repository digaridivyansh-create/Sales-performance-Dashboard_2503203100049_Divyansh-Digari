-- ============================================================
-- SALES PERFORMANCE DASHBOARD
-- P7: Database Schema - SQLite
-- ============================================================

PRAGMA foreign_keys = ON;

-- 1. CUSTOMER DIMENSION
CREATE TABLE IF NOT EXISTS dim_customers (
    customer_id TEXT PRIMARY KEY,
    customer_name TEXT NOT NULL,
    segment TEXT NOT NULL,
    city TEXT,
    state TEXT,
    region_id TEXT,
    signup_date TEXT,
    FOREIGN KEY (region_id) REFERENCES dim_regions(region_id)
);

-- 2. PRODUCT DIMENSION
CREATE TABLE IF NOT EXISTS dim_products (
    product_id TEXT PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    subcategory TEXT,
    unit_cost REAL NOT NULL CHECK (unit_cost >= 0),
    list_price REAL NOT NULL CHECK (list_price >= 0)
);

-- 3. REGION DIMENSION
CREATE TABLE IF NOT EXISTS dim_regions (
    region_id TEXT PRIMARY KEY,
    region_name TEXT NOT NULL UNIQUE,
    region_manager TEXT
);

-- 4. DATE DIMENSION
CREATE TABLE IF NOT EXISTS dim_date (
    date_key INTEGER PRIMARY KEY,
    full_date TEXT NOT NULL UNIQUE,
    year INTEGER NOT NULL,
    quarter INTEGER NOT NULL CHECK (quarter BETWEEN 1 AND 4),
    month INTEGER NOT NULL CHECK (month BETWEEN 1 AND 12),
    month_name TEXT NOT NULL,
    day INTEGER NOT NULL CHECK (day BETWEEN 1 AND 31),
    day_name TEXT NOT NULL
);

-- 5. SALES FACT TABLE
CREATE TABLE IF NOT EXISTS fact_sales (
    sales_id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL,
    order_date TEXT NOT NULL,
    date_key INTEGER NOT NULL,
    customer_id TEXT NOT NULL,
    product_id TEXT NOT NULL,
    region_id TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price REAL NOT NULL CHECK (unit_price >= 0),
    discount_pct REAL NOT NULL
        CHECK (discount_pct >= 0 AND discount_pct <= 1),
    payment_method TEXT,

    FOREIGN KEY (date_key) REFERENCES dim_date(date_key),
    FOREIGN KEY (customer_id) REFERENCES dim_customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES dim_products(product_id),
    FOREIGN KEY (region_id) REFERENCES dim_regions(region_id)
);

-- 6. RETURNS FACT TABLE
CREATE TABLE IF NOT EXISTS fact_returns (
    return_id TEXT PRIMARY KEY,
    sales_id TEXT NOT NULL,
    return_date TEXT NOT NULL,
    return_date_key INTEGER NOT NULL,
    return_quantity INTEGER NOT NULL CHECK (return_quantity > 0),
    return_reason TEXT,
    refund_amount REAL NOT NULL CHECK (refund_amount >= 0),

    FOREIGN KEY (sales_id) REFERENCES fact_sales(sales_id),
    FOREIGN KEY (return_date_key) REFERENCES dim_date(date_key)
);

-- INDEXES FOR COMMON JOINS AND FILTERS
CREATE INDEX IF NOT EXISTS idx_sales_customer
    ON fact_sales(customer_id);

CREATE INDEX IF NOT EXISTS idx_sales_product
    ON fact_sales(product_id);

CREATE INDEX IF NOT EXISTS idx_sales_region
    ON fact_sales(region_id);

CREATE INDEX IF NOT EXISTS idx_sales_date
    ON fact_sales(date_key);

CREATE INDEX IF NOT EXISTS idx_returns_sales
    ON fact_returns(sales_id);

CREATE INDEX IF NOT EXISTS idx_returns_date
    ON fact_returns(return_date_key);
