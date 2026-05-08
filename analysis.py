import pandas as pd

# Load dataset
df = pd.read_csv("data/SampleSuperstore.csv", encoding='latin1')

# Show first rows
print(df.head())

# Dataset info
print(df.info())

# Null values
print(df.isnull().sum())

# Remove duplicates
df.drop_duplicates(inplace=True)

# Convert date column
df['Order Date'] = pd.to_datetime(df['Order Date'])

print("Data Cleaning Done")

# Total sales
total_sales = df['Sales'].sum()

print("\nTotal Sales:", total_sales)

# Top products
top_products = df.groupby('Product Name')['Sales'].sum()

top_products = top_products.sort_values(ascending=False)

print("\nTop 10 Products:")

print(top_products.head(10))

# Monthly sales
df['Month'] = df['Order Date'].dt.month

monthly_sales = df.groupby('Month')['Sales'].sum()

print("\nMonthly Sales:")

print(monthly_sales)