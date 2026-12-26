import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load dataset
df = pd.read_csv("sales_data.csv")

# Calculate sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Dashboard title
st.title("📊 Sales Analytics Dashboard")
st.write("Company Sales Performance Analysis")

# KPI calculations
total_revenue = df["Total_Sales"].sum()
total_quantity = df["Quantity"].sum()
total_products = df["Product"].nunique()

best_product = (
    df.groupby("Product")["Total_Sales"]
    .sum().idxmax()
)

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"₹{total_revenue:,}")
col2.metric("Quantity Sold", total_quantity)
col3.metric("Products", total_products)
col4.metric("Best Product", best_product)

st.divider()

# Product filter

# Date Filter
st.subheader("📅 Sales Filters")

col1, col2 = st.columns(2)

with col1:
    start_date = st.date_input(
        "Start Date",
        df["Date"].min().date()
    )

with col2:
    end_date = st.date_input(
        "End Date",
        df["Date"].max().date()
    )

# Category Filter
categories = ["All"] + sorted(df["Category"].unique())

selected_category = st.selectbox(
    "Select Category",
    categories
)

# Apply filters
filtered_df = df[
    (df["Date"].dt.date >= start_date) &
    (df["Date"].dt.date <= end_date)
]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

# Product Filter
products = ["All"] + sorted(filtered_df["Product"].unique())

selected_product = st.selectbox(
    "Select Product",
    products
)

if selected_product != "All":
    filtered_df = filtered_df[
        filtered_df["Product"] == selected_product
    ]

# Filtered Revenue
st.subheader("📊 Filtered Sales Analysis")

st.metric(
    "Filtered Revenue",
    f"₹{filtered_df['Total_Sales'].sum():,}"
)

# Product Chart
product_sales = filtered_df.groupby(
    "Product"
)["Total_Sales"].sum()

st.bar_chart(product_sales)

# Monthly Sales
filtered_df["Month"] = filtered_df["Date"].dt.strftime("%Y-%m")

monthly_sales = filtered_df.groupby(
    "Month"
)["Total_Sales"].sum()

st.line_chart(monthly_sales)

# Data Table
st.subheader("Sales Data Table")

st.dataframe(filtered_df, use_container_width=True)

# Download CSV
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Sales Report",
    data=csv,
    file_name="sales_report.csv",
    mime="text/csv"
)


# Product sales chart
product_sales = filtered_df.groupby(
    "Product"
)["Total_Sales"].sum()

st.bar_chart(product_sales)

# Monthly sales
st.subheader("Monthly Sales Analysis")

df["Month"] = df["Date"].dt.strftime("%Y-%m")

monthly_sales = df.groupby(
    "Month"
)["Total_Sales"].sum()

st.line_chart(monthly_sales)

# Display dataset
st.subheader("Sales Data Table")
st.dataframe(filtered_df, width="stretch")