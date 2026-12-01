
-- Day 12: Data Quality Testing
-- Database: shop.db
-- These queries identify records that violate data quality rules.
-- All queries are read-only.

-- Rule 1: Every order belongs to a customer that exists.
SELECT o.id, o.customer_id
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.id
WHERE c.id IS NULL;


-- Rule 2: No two customers share an email address.
SELECT email, COUNT(*) AS customer_count
FROM customers
WHERE email IS NOT NULL
GROUP BY email
HAVING COUNT(*) > 1;


-- Rule 3: Every order item has a quantity of at least 1.
SELECT *
FROM order_items
WHERE quantity < 1 OR quantity IS NULL;


-- Rule 4: No product has negative stock.
SELECT *
FROM products
WHERE stock < 0;


-- Rule 5: Every order has at least one item.
SELECT o.id AS order_id
FROM orders o
LEFT JOIN order_items oi ON oi.order_id = o.id
WHERE oi.order_id IS NULL;


-- Stretch exercise: Every order total must equal
-- the sum of quantity multiplied by unit price.
-- Expected: 0 rows.
-- Actual: 1 violation (order ID 57).

SELECT
    o.id AS order_id,
    o.total AS stored_total,
    ROUND(COALESCE(SUM(oi.quantity * oi.unit_price), 0), 2) AS calculated_total,
    ROUND(o.total - COALESCE(SUM(oi.quantity * oi.unit_price), 0), 2) AS difference
FROM orders o
LEFT JOIN order_items oi ON o.id = oi.order_id
GROUP BY o.id, o.total
HAVING ROUND(o.total, 2) !=
       ROUND(COALESCE(SUM(oi.quantity * oi.unit_price), 0), 2);