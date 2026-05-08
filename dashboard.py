import streamlit as st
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

# Total sales
total_sales = df['Sales'].sum()

# Top products
top_products = df.groupby('Product Name')['Sales'].sum()

top_products = top_products.sort_values(ascending=False).head(10)

# Monthly sales
monthly_sales = df.groupby('Month')['Sales'].sum()

# ===============================
# DASHBOARD UI
# ===============================

st.title("Sales Data Analysis Dashboard")

# Total sales
st.header(f"Total Sales: ₹{total_sales:,.2f}")

# ===============================
# LINE CHART
# ===============================

st.subheader("Monthly Sales Trend")

fig1, ax1 = plt.subplots()

ax1.plot(
    monthly_sales.index,
    monthly_sales.values
)

ax1.set_xlabel("Month")

ax1.set_ylabel("Sales")

st.pyplot(fig1)

# ===============================
# BAR CHART
# ===============================

st.subheader("Top 10 Products")

fig2, ax2 = plt.subplots()

top_products.plot(
    kind='bar',
    ax=ax2
)

ax2.set_xlabel("Products")

ax2.set_ylabel("Sales")

st.pyplot(fig2)