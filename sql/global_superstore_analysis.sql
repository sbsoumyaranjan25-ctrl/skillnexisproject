-- Import processed superstore CSV as orders; syntax shown is SQLite-compatible.
SELECT SUM(Sales) total_sales, SUM(Profit) total_profit, COUNT(DISTINCT "Order ID") total_orders, COUNT(DISTINCT "Customer ID") customers FROM orders;
SELECT "Order Year", SUM(Sales) sales, SUM(Profit) profit FROM orders GROUP BY "Order Year" ORDER BY "Order Year";
SELECT Category, SUM(Sales) sales, SUM(Profit) profit FROM orders GROUP BY Category ORDER BY sales DESC;
SELECT Region, SUM(Sales) sales, SUM(Profit) profit FROM orders GROUP BY Region ORDER BY sales DESC;
SELECT "Product Name", SUM(Sales) sales, SUM(Profit) profit FROM orders GROUP BY "Product Name" HAVING SUM(Profit)<0 ORDER BY profit;
