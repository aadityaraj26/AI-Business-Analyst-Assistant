CATEGORY_SALES_QUERY = """
SELECT
    Category,
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM order_details od
JOIN products p
ON od."Product ID" = p."Product ID"
GROUP BY Category
ORDER BY Total_Sales DESC;
"""

REGION_SALES_QUERY = """
SELECT
    l.Region,
    ROUND(SUM(od.Sales), 2) AS Total_Sales,
    ROUND(SUM(od.Profit), 2) AS Total_Profit
FROM order_details od
JOIN orders o
ON od."Order ID" = o."Order ID"
JOIN locations l
ON o."Order ID" = l."Order ID"
GROUP BY l.Region
ORDER BY Total_Sales DESC;
"""