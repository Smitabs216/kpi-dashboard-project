import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/superstore_sales_dataset.csv")

# Create SQLite database
conn = sqlite3.connect("kpi_dashboard.db")

# Store data into SQL table
df.to_sql("sales", conn, if_exists="replace", index=False)

print("Database created successfully!")

# KPI 1: Total Sales
query1 = """
SELECT SUM(Sales) AS Total_Sales
FROM sales
"""

total_sales = pd.read_sql(query1, conn)

print("\nTotal Sales:")
print(total_sales)

# KPI 2: Total Profit
query2 = """
SELECT SUM(Profit) AS Total_Profit
FROM sales
"""

total_profit = pd.read_sql(query2, conn)

print("\nTotal Profit:")
print(total_profit)

# KPI 3: Region-wise Sales
query3 = """
SELECT Region, SUM(Sales) AS Revenue
FROM sales
GROUP BY Region
"""

region_sales = pd.read_sql(query3, conn)

print("\nRegion-wise Sales:")
print(region_sales)

# Visualization
region_sales.plot(x="Region", y="Revenue", kind="bar")

plt.title("Region-wise Revenue")
plt.ylabel("Revenue")

plt.savefig("dashboard/revenue_chart.png")

plt.show()

# Close connection
conn.close()