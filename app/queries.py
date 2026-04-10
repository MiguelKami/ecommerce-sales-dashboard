DATE_BOUNDS_QUERY = """
SELECT 
    MIN(order_date) AS min_date,
    MAX(order_date) AS max_date
FROM orders;
"""

CATEGORIES_QUERY = """
SELECT DISTINCT category
FROM products
ORDER BY category;
"""


TOTAL_REVENUE_QUERY = """
SELECT COALESCE(SUM(o.total_amount),0) AS total_revenue
FROM orders o
WHERE o.order_date BETWEEN %s AND %s;
"""

TOTAL_ORDERS_QUERY = """
SELECT COUNT(*) AS total_orders
FROM orders
WHERE order_date BETWEEN %s AND %s;
"""

AVG_ORDER_QUERY = """
SELECT COALESCE(AVG(total_amount),0) AS avg_order_value
FROM orders
WHERE order_date BETWEEN %s AND %s;
"""

DAILY_REVENUE_QUERY = """
SELECT 
    order_date,
    SUM(total_amount) AS daily_revenue
FROM orders
WHERE order_date BETWEEN %s AND %s
GROUP BY order_date
ORDER BY order_date;
"""

ORDERS_PER_DAY_QUERY = """
SELECT 
    order_date,
    COUNT(*) AS orders_per_day
FROM orders
WHERE order_date BETWEEN %s AND %s
GROUP BY order_date
ORDER BY order_date;
"""

TOP_PRODUCTS_QUERY = """
SELECT 
    p.product_name,
    SUM(oi.line_total) AS total_revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
JOIN orders o
    ON oi.order_id = o.order_id
WHERE o.order_date BETWEEN %s AND %s
GROUP BY p.product_id, p.product_name
ORDER BY total_revenue DESC
LIMIT 5;
"""

CATEGORY_REVENUE_QUERY = """
SELECT
    p.category,
    SUM(oi.line_total) AS total_revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
JOIN orders o
    ON oi.order_id = o.order_id
WHERE o.order_date BETWEEN %s AND %s
GROUP BY p.category
ORDER BY total_revenue DESC;
"""

TOP_CUSTOMERS_QUERY = """
SELECT
    c.first_name,
    c.last_name,
    SUM(o.total_amount) AS total_spent
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.first_name, c.last_name
ORDER BY total_spent DESC
LIMIT 5;
"""