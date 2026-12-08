-- 1. View all sales records
SELECT * FROM RETAIL_SALES;

-- 2. Calculate total revenue
SELECT
    SUM(total_sales) AS total_revenue
FROM RETAIL_SALES;

-- 3. Product-wise sales analysis
SELECT
    product,
    SUM(quantity) AS total_quantity,
    SUM(total_sales) AS total_revenue
FROM RETAIL_SALES
GROUP BY product;

-- 4. Find highest revenue product
SELECT
    product,
    SUM(total_sales) AS total_revenue
FROM RETAIL_SALES
GROUP BY product
ORDER BY total_revenue DESC
LIMIT 1;

-- 5. Daily sales analysis
SELECT
    order_date,
    SUM(total_sales) AS daily_revenue
FROM RETAIL_SALES
GROUP BY order_date
ORDER BY order_date;
