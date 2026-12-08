
-- 1. View all sales records
SELECT * FROM sales;

-- 2. Calculate total revenue
SELECT SUM(quantity * unit_price) AS total_revenue
FROM sales;

-- 3. Product-wise sales
SELECT
    product,
    SUM(quantity) AS total_quantity,
    SUM(quantity * unit_price) AS total_sales
FROM sales
GROUP BY product;

-- 4. Find highest sales product
SELECT
    product,
    SUM(quantity * unit_price) AS total_sales
FROM sales
GROUP BY product
ORDER BY total_sales DESC
LIMIT 1;
