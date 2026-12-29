-- Sales & Customer Behavior Analysis

-- 1. Calculate Total Revenue
SELECT SUM(Quantity * UnitPrice) AS Total_Revenue
FROM sales_data;

-- 2. Total Number of Orders
SELECT COUNT(DISTINCT OrderID) AS Total_Orders
FROM sales_data;

-- 3. Best Selling Products
SELECT Product, SUM(Quantity) AS Total_Quantity
FROM sales_data
GROUP BY Product
ORDER BY Total_Quantity DESC;

-- 4. City-wise Revenue
SELECT City, SUM(Quantity * UnitPrice) AS Revenue
FROM sales_data
GROUP BY City
ORDER BY Revenue DESC;

-- 5. Category-wise Revenue
SELECT Category, SUM(Quantity * UnitPrice) AS Revenue
FROM sales_data
GROUP BY Category;
