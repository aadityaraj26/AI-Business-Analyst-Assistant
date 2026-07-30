from database import run_query


def get_dashboard_metrics():

    query = """
    SELECT
        ROUND(SUM(Sales), 2) AS total_sales,
        COUNT(DISTINCT "Order ID") AS total_orders,
        COUNT(DISTINCT "Product ID") AS total_products,
        ROUND(SUM(Profit), 2) AS total_profit
    FROM order_details;
    """

    return run_query(query).iloc[0]