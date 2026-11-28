-- ============================================================
-- SALES PERFORMANCE DASHBOARD
-- P8: ANALYTICAL SQL QUERIES
-- Database: SQLite
-- Currency: INR
-- ============================================================

-- QUERY 1: Overall sales performance
-- Revenue is calculated after discount.
-- Gross profit is before returns and operating expenses.

SELECT
    COUNT(*) AS total_sales_records,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS units_sold,
    ROUND(SUM(quantity * unit_price * (1 - discount_pct)), 2)
        AS discounted_revenue,
    ROUND(SUM(quantity * unit_price), 2)
        AS revenue_before_discount,
    ROUND(SUM(quantity * unit_cost), 2)
        AS estimated_cost_of_goods_sold,
    ROUND(
        SUM(quantity * unit_price * (1 - discount_pct))
        - SUM(quantity * unit_cost), 2
    ) AS estimated_gross_profit,
    ROUND(
        100.0 * (
            SUM(quantity * unit_price * (1 - discount_pct))
            - SUM(quantity * unit_cost)
        ) / NULLIF(SUM(quantity * unit_price * (1 - discount_pct)), 0),
        2
    ) AS gross_profit_margin_pct
FROM fact_sales fs
JOIN dim_products dp ON fs.product_id = dp.product_id;


-- QUERY 2: Monthly sales and profit trend

SELECT
    dd.year,
    dd.month,
    dd.month_name,
    COUNT(DISTINCT fs.order_id) AS total_orders,
    SUM(fs.quantity) AS units_sold,
    ROUND(
        SUM(fs.quantity * fs.unit_price * (1 - fs.discount_pct)), 2
    ) AS discounted_revenue,
    ROUND(
        SUM(fs.quantity * fs.unit_price * (1 - fs.discount_pct))
        - SUM(fs.quantity * dp.unit_cost), 2
    ) AS estimated_gross_profit
FROM fact_sales fs
JOIN dim_date dd ON fs.date_key = dd.date_key
JOIN dim_products dp ON fs.product_id = dp.product_id
GROUP BY dd.year, dd.month, dd.month_name
ORDER BY dd.year, dd.month;


-- QUERY 3: Region-wise sales performance

SELECT
    dr.region_name,
    COUNT(DISTINCT fs.order_id) AS total_orders,
    COUNT(*) AS sales_records,
    SUM(fs.quantity) AS units_sold,
    ROUND(
        SUM(fs.quantity * fs.unit_price * (1 - fs.discount_pct)), 2
    ) AS discounted_revenue,
    ROUND(
        SUM(fs.quantity * fs.unit_price * (1 - fs.discount_pct))
        - SUM(fs.quantity * dp.unit_cost), 2
    ) AS estimated_gross_profit
FROM fact_sales fs
JOIN dim_regions dr ON fs.region_id = dr.region_id
JOIN dim_products dp ON fs.product_id = dp.product_id
GROUP BY dr.region_id, dr.region_name
ORDER BY discounted_revenue DESC;


-- QUERY 4: Product and category performance

SELECT
    dp.category,
    dp.subcategory,
    dp.product_name,
    SUM(fs.quantity) AS units_sold,
    COUNT(DISTINCT fs.order_id) AS total_orders,
    ROUND(
        SUM(fs.quantity * fs.unit_price * (1 - fs.discount_pct)), 2
    ) AS discounted_revenue,
    ROUND(
        SUM(fs.quantity * fs.unit_price * (1 - fs.discount_pct))
        - SUM(fs.quantity * dp.unit_cost), 2
    ) AS estimated_gross_profit
FROM fact_sales fs
JOIN dim_products dp ON fs.product_id = dp.product_id
GROUP BY dp.product_id, dp.category, dp.subcategory, dp.product_name
ORDER BY discounted_revenue DESC;


-- QUERY 5: Top 10 customers by discounted revenue

SELECT
    dc.customer_id,
    dc.customer_name,
    dc.segment,
    dc.city,
    dc.state,
    COUNT(DISTINCT fs.order_id) AS total_orders,
    SUM(fs.quantity) AS units_purchased,
    ROUND(
        SUM(fs.quantity * fs.unit_price * (1 - fs.discount_pct)), 2
    ) AS discounted_revenue
FROM fact_sales fs
JOIN dim_customers dc ON fs.customer_id = dc.customer_id
GROUP BY dc.customer_id, dc.customer_name, dc.segment, dc.city, dc.state
ORDER BY discounted_revenue DESC
LIMIT 10;


-- QUERY 6: Return analysis by reason

SELECT
    return_reason,
    COUNT(*) AS return_transactions,
    SUM(return_quantity) AS units_returned,
    ROUND(SUM(refund_amount), 2) AS total_refund_amount
FROM fact_returns
GROUP BY return_reason
ORDER BY total_refund_amount DESC;


-- QUERY 7: Payment method analysis

SELECT
    payment_method,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(*) AS sales_records,
    SUM(quantity) AS units_sold,
    ROUND(
        SUM(quantity * unit_price * (1 - discount_pct)), 2
    ) AS discounted_revenue
FROM fact_sales
GROUP BY payment_method
ORDER BY discounted_revenue DESC;


-- QUERY 8: Discount analysis

SELECT
    CASE
        WHEN discount_pct = 0 THEN 'No Discount'
        WHEN discount_pct <= 0.10 THEN 'Up to 10%'
        WHEN discount_pct <= 0.20 THEN '10% to 20%'
        WHEN discount_pct <= 0.30 THEN '20% to 30%'
        WHEN discount_pct <= 0.50 THEN '30% to 50%'
        ELSE 'Above 50%'
    END AS discount_band,
    COUNT(*) AS sales_records,
    SUM(quantity) AS units_sold,
    ROUND(
        SUM(quantity * unit_price * (1 - discount_pct)), 2
    ) AS discounted_revenue
FROM fact_sales
GROUP BY discount_band
ORDER BY MIN(discount_pct);


-- QUERY 9: Return performance by month

SELECT
    dd.year,
    dd.month,
    dd.month_name,
    COUNT(fr.return_id) AS return_transactions,
    SUM(fr.return_quantity) AS units_returned,
    ROUND(SUM(fr.refund_amount), 2) AS total_refunds
FROM fact_returns fr
JOIN dim_date dd ON fr.return_date_key = dd.date_key
GROUP BY dd.year, dd.month, dd.month_name
ORDER BY dd.year, dd.month;


-- QUERY 10: Sales performance by customer segment

SELECT
    dc.segment,
    COUNT(DISTINCT fs.order_id) AS total_orders,
    COUNT(DISTINCT fs.customer_id) AS total_customers,
    SUM(fs.quantity) AS units_sold,
    ROUND(
        SUM(fs.quantity * fs.unit_price * (1 - fs.discount_pct)), 2
    ) AS discounted_revenue,
    ROUND(
        SUM(fs.quantity * fs.unit_price * (1 - fs.discount_pct))
        - SUM(fs.quantity * dp.unit_cost), 2
    ) AS estimated_gross_profit
FROM fact_sales fs
JOIN dim_customers dc ON fs.customer_id = dc.customer_id
JOIN dim_products dp ON fs.product_id = dp.product_id
GROUP BY dc.segment
ORDER BY discounted_revenue DESC;


-- QUERY 11: Overall return summary

SELECT
    COUNT(*) AS return_transactions,
    COUNT(DISTINCT sales_id) AS sales_records_with_returns,
    SUM(return_quantity) AS total_units_returned,
    ROUND(SUM(refund_amount), 2) AS total_refund_amount
FROM fact_returns;


-- QUERY 12: Sales records with their return details

SELECT
    fs.sales_id,
    fs.order_id,
    fs.order_date,
    fs.quantity AS quantity_sold,
    COALESCE(SUM(fr.return_quantity), 0) AS quantity_returned,
    ROUND(
        fs.quantity * fs.unit_price * (1 - fs.discount_pct), 2
    ) AS discounted_sales_value,
    ROUND(COALESCE(SUM(fr.refund_amount), 0), 2) AS total_refund
FROM fact_sales fs
LEFT JOIN fact_returns fr ON fs.sales_id = fr.sales_id
GROUP BY
    fs.sales_id,
    fs.order_id,
    fs.order_date,
    fs.quantity,
    fs.unit_price,
    fs.discount_pct
ORDER BY fs.order_date, fs.sales_id;

-- ============================================================
-- END OF P8 ANALYTICAL QUERIES
-- ============================================================
