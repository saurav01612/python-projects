import pandas as pd

# Load sales dataset
df = pd.read_csv("sales_data.csv")

# Calculate total sales
df["TotalSales"] = df["Quantity"] * df["UnitPrice"]

print("SALES ANALYSIS REPORT")
print("---------------------")

# Total Revenue
print("\nTotal Revenue:", df["TotalSales"].sum())

# Total Orders
print("Total Orders:", df["OrderID"].nunique())

# Best Selling Product
product_sales = df.groupby("Product")["Quantity"].sum()
print("\nProduct-wise Quantity Sold:")
print(product_sales)

print("\nBest Selling Product:")
print(product_sales.idxmax())

# City-wise Revenue
print("\nCity-wise Revenue:")
print(df.groupby("City")["TotalSales"].sum())

# Monthly Revenue
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.strftime("%B")

print("\nMonthly Revenue:")
print(df.groupby("Month")["TotalSales"].sum())
