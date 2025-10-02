import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to the SQLite database
conn = sqlite3.connect("sales_data.db")

# SQL query
query = """
SELECT product_name AS product,
       SUM(units_sold) AS total_qty,
       SUM(total_revenue) AS revenue
FROM sales_data
GROUP BY product_name
"""

# Load query results into a pandas DataFrame
df = pd.read_sql_query(query, conn)

# Close the connection
conn.close()

# Print DataFrame
print(df)

# Plot bar chart of revenue by product
df.plot(kind="bar", x="product", y="revenue", legend=False)
plt.ylabel("Revenue ($)")
plt.title("Revenue by Product")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Save chart
plt.savefig("sales_chart.png")
plt.show()
