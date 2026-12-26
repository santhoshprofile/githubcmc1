import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("sales_data.csv")

# Display dataset
print("===== SALES DATA =====")
print(df)

# Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

# Total revenue
total_sales = df["Total_Sales"].sum()

print("\n===== SALES REPORT =====")
print("Total Sales: ₹", total_sales)

# Average sales
print("Average Sales: ₹", df["Total_Sales"].mean())

# Product-wise sales
print("\n===== PRODUCT WISE SALES =====")
print(df.groupby("Product")["Total_Sales"].sum())

# Best selling product by revenue
best_product = df.groupby("Product")["Total_Sales"].sum().idxmax()

print("\nBest Product:", best_product)

# ===== DATA VISUALIZATION =====

# Product-wise sales
product_sales = df.groupby("Product")["Total_Sales"].sum()

# Create bar chart
plt.figure(figsize=(9, 5))

sns.barplot(
    x=product_sales.index,
    y=product_sales.values
)

plt.title("Product Wise Sales Analysis")
plt.xlabel("Products")
plt.ylabel("Total Sales (INR)")

plt.xticks(rotation=20)
plt.tight_layout()
plt.show()

# ===== MONTHLY SALES ANALYSIS =====

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Extract month
df["Month"] = df["Date"].dt.to_period("M").astype(str)

# Calculate monthly sales
monthly_sales = df.groupby("Month")["Total_Sales"].sum()

print("\n===== MONTHLY SALES =====")
print(monthly_sales)

# Create monthly sales graph
plt.figure(figsize=(9, 5))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=2
)

plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales (INR)")
plt.grid(True)

plt.tight_layout()
plt.show()

# ===== BUSINESS INSIGHTS =====

# Highest revenue month
best_month = monthly_sales.idxmax()

# Highest monthly revenue
highest_sales = monthly_sales.max()

# Average monthly revenue
average_monthly_sales = monthly_sales.mean()

# Total quantity sold
total_quantity = df["Quantity"].sum()

print("\n===== BUSINESS INSIGHTS =====")

print("Best Month:", best_month)

print("Highest Monthly Sales: ₹", highest_sales)

print("Average Monthly Sales: ₹", average_monthly_sales)

print("Total Quantity Sold:", total_quantity)