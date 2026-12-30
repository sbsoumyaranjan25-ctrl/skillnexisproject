-- Import data/processed/sql_sales_200.csv as sales_orders
SELECT COUNT(DISTINCT order_id) AS orders, SUM(total_price) AS revenue, AVG(total_price) AS average_order_value FROM sales_orders;
SELECT customer_name, SUM(total_price) AS revenue FROM sales_orders GROUP BY customer_name ORDER BY revenue DESC LIMIT 10;
SELECT category, SUM(total_price) AS revenue, SUM(quantity) AS units FROM sales_orders GROUP BY category ORDER BY revenue DESC;
SELECT region, SUM(total_price) AS revenue FROM sales_orders GROUP BY region ORDER BY revenue DESC;
SELECT order_id, total_price, CASE WHEN total_price>=10000 THEN 'High' WHEN total_price>=5000 THEN 'Medium' ELSE 'Low' END AS order_band FROM sales_orders;
SELECT customer_name, SUM(total_price) AS revenue FROM sales_orders GROUP BY customer_name HAVING SUM(total_price)>(SELECT AVG(total_price) FROM sales_orders);
