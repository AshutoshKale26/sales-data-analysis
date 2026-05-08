import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    "data/SampleSuperstore.csv",
    encoding='latin1'
)

# Convert date
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Month column
df['Month'] = df['Order Date'].dt.month

# ===============================
# LINE GRAPH
# ===============================

monthly_sales = df.groupby('Month')['Sales'].sum()

plt.figure(figsize=(10,5))

plt.plot(monthly_sales.index, monthly_sales.values)

plt.title("Monthly Sales Trend")

plt.xlabel("Month")

plt.ylabel("Sales")

plt.grid(True)

plt.show()

# ===============================
# BAR GRAPH
# ===============================

top_products = df.groupby('Product Name')['Sales'].sum()

top_products = top_products.sort_values(ascending=False).head(10)

plt.figure(figsize=(12,6))

top_products.plot(kind='bar')

plt.title("Top 10 Selling Products")

plt.xlabel("Products")

plt.ylabel("Sales")

plt.show()