import pandas as pd

# --- Sample Data ---
customers = pd.DataFrame({
    'customer_id': [1, 2, 3],
    'customer_name': ['Alice', 'Bob', 'Charlie'],
    'city': ['Delhi', 'Mumbai', 'Bangalore']
})

products = pd.DataFrame({
    'product_id': [101, 102, 103],
    'product_name': ['Laptop', 'Phone', 'Table'],
    'category': ['Electronics', 'Electronics', 'Furniture'],
    'price': [70000, 30000, 15000]
})

orders = pd.DataFrame({
    'order_id': [1, 2, 3],
    'customer_id': [1, 2, 3],
    'product_id': [101, 102, 103],
    'quantity': [1, 2, 1],
    'total_price': [70000, 60000, 15000]  # quantity * price
})

# --- Save CSVs ---
customers.to_csv("customers.csv", index=False)
products.to_csv("products.csv", index=False)
orders.to_csv("orders.csv", index=False)

print("CSV files created successfully!")
