import pandas as pd
import matplotlib.pyplot as plt

# Load the data
customers = pd.read_csv('customers.csv')
products = pd.read_csv('products.csv')
orders = pd.read_csv('orders.csv')

# Merge the data
df = orders.merge(customers, on='customer_id').merge(products, on='product_id')

# Total revenue by product
product_revenue = df.groupby('product_name')['total_price'].sum().sort_values(ascending=False)
print("Top Products by Revenue:\n", product_revenue.head())

# Sales by city
city_sales = df.groupby('city')['total_price'].sum().sort_values(ascending=False)
print("\nSales by City:\n", city_sales)

# Plot top 5 products
product_revenue.head(5).plot(kind='bar', title='Top 5 Products by Revenue')
plt.ylabel('Revenue')
plt.tight_layout()
plt.show()
