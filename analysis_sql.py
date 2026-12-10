import os
import sqlite3
import pandas as pd

BASE = r"D:\Nuha Nazil\Education\DA Projects\nuha portfolio\project4-ecommerce-segmentation"

# Load the CSV into an in-memory SQL database
df = pd.read_csv(os.path.join(BASE, "data", "ecommerce_customers.csv"))
conn = sqlite3.connect(":memory:")
df.to_sql("customers", conn, index=False)

os.makedirs(os.path.join(BASE, "sql_results"), exist_ok=True)


def run_query(name, sql):
    result = pd.read_sql_query(sql, conn)
    result.to_csv(os.path.join(BASE, "sql_results", f"{name}.csv"), index=False)
    print(f"\n=== {name} ===")
    print(result.to_string(index=False))
    return result


# Query 1: Segment distribution
run_query("1_segment_distribution", """
    SELECT Customer_Segment,
           COUNT(*) AS Customers,
           ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM customers), 1) AS Pct_of_Total
    FROM customers
    GROUP BY Customer_Segment
    ORDER BY Customers DESC
""")

# Query 2: Avg spend, orders, satisfaction by segment
run_query("2_segment_averages", """
    SELECT Customer_Segment,
           ROUND(AVG(Total_Spend_USD), 2) AS Avg_Spend_USD,
           ROUND(AVG(Total_Orders), 1) AS Avg_Orders,
           ROUND(AVG(Satisfaction_Score), 2) AS Avg_Satisfaction
    FROM customers
    GROUP BY Customer_Segment
    ORDER BY Avg_Spend_USD DESC
""")

# Query 3: Country breakdown by segment
run_query("3_country_by_segment", """
    SELECT Country,
           COUNT(*) AS Total,
           SUM(CASE WHEN Customer_Segment = 'Champion' THEN 1 ELSE 0 END) AS Champion,
           SUM(CASE WHEN Customer_Segment = 'Loyal' THEN 1 ELSE 0 END) AS Loyal,
           SUM(CASE WHEN Customer_Segment = 'Potential Loyalist' THEN 1 ELSE 0 END) AS Potential_Loyalist,
           SUM(CASE WHEN Customer_Segment = 'Regular' THEN 1 ELSE 0 END) AS Regular,
           SUM(CASE WHEN Customer_Segment = 'At Risk' THEN 1 ELSE 0 END) AS At_Risk,
           SUM(CASE WHEN Customer_Segment = 'Lost' THEN 1 ELSE 0 END) AS Lost
    FROM customers
    GROUP BY Country
    ORDER BY Total DESC
""")

# Query 4: Device preference by segment
run_query("4_device_by_segment", """
    SELECT Customer_Segment,
           COUNT(*) AS Total,
           SUM(CASE WHEN Device = 'Mobile' THEN 1 ELSE 0 END) AS Mobile,
           SUM(CASE WHEN Device = 'Desktop' THEN 1 ELSE 0 END) AS Desktop,
           SUM(CASE WHEN Device = 'Tablet' THEN 1 ELSE 0 END) AS Tablet,
           ROUND(SUM(CASE WHEN Device = 'Mobile' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS Mobile_Pct
    FROM customers
    GROUP BY Customer_Segment
    ORDER BY Total DESC
""")

# Query 5: Top 3 preferred categories per segment
run_query("5_top_categories_by_segment", """
    SELECT Customer_Segment, Preferred_Category, Customers, Category_Rank
    FROM (
        SELECT Customer_Segment,
               Preferred_Category,
               COUNT(*) AS Customers,
               ROW_NUMBER() OVER (
                   PARTITION BY Customer_Segment
                   ORDER BY COUNT(*) DESC
               ) AS Category_Rank
        FROM customers
        GROUP BY Customer_Segment, Preferred_Category
    )
    WHERE Category_Rank <= 3
    ORDER BY Customer_Segment, Category_Rank
""")

# Query 6: At Risk and Lost customer profiles
run_query("6_at_risk_lost_profiles", """
    SELECT Customer_Segment,
           COUNT(*) AS Customers,
           ROUND(AVG(Age), 1) AS Avg_Age,
           ROUND(AVG(Total_Spend_USD), 2) AS Avg_Spend_USD,
           ROUND(AVG(Total_Orders), 1) AS Avg_Orders,
           ROUND(AVG(Days_Since_Last_Purchase), 0) AS Avg_Days_Since_Purchase,
           ROUND(AVG(Satisfaction_Score), 2) AS Avg_Satisfaction,
           ROUND(AVG(Total_Returns), 2) AS Avg_Returns,
           ROUND(AVG(Loyalty_Years), 1) AS Avg_Loyalty_Years
    FROM customers
    WHERE Customer_Segment IN ('At Risk', 'Lost')
    GROUP BY Customer_Segment
""")

# Query 7: Champion vs Lost comparison
run_query("7_champion_vs_lost", """
    SELECT Customer_Segment,
           COUNT(*) AS Customers,
           ROUND(AVG(Age), 1) AS Avg_Age,
           ROUND(AVG(Total_Spend_USD), 2) AS Avg_Spend_USD,
           ROUND(AVG(Total_Orders), 1) AS Avg_Orders,
           ROUND(AVG(Avg_Order_Value_USD), 2) AS Avg_Order_Value_USD,
           ROUND(AVG(Days_Since_Last_Purchase), 0) AS Avg_Days_Since_Purchase,
           ROUND(AVG(Satisfaction_Score), 2) AS Avg_Satisfaction,
           ROUND(AVG(Total_Returns), 2) AS Avg_Returns,
           ROUND(AVG(Loyalty_Years), 1) AS Avg_Loyalty_Years
    FROM customers
    WHERE Customer_Segment IN ('Champion', 'Lost')
    GROUP BY Customer_Segment
""")

# Query 8: Discount usage by segment
run_query("8_discount_by_segment", """
    SELECT Customer_Segment,
           COUNT(*) AS Customers,
           SUM(CASE WHEN Discount_Used IN (1, '1', 'True', 'Yes', 'Y') THEN 1 ELSE 0 END) AS Used_Discount,
           ROUND(SUM(CASE WHEN Discount_Used IN (1, '1', 'True', 'Yes', 'Y') THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS Discount_Pct
    FROM customers
    GROUP BY Customer_Segment
    ORDER BY Discount_Pct DESC
""")