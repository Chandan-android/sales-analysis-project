# Step 1: Import libraries

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 2: Load dataset

df = pd.read_excel("Product-Sales-Region.xlsx")

# Step 3: Quick overview

print("Dataset Shape:", df.shape)
print("Columns:", df.columns)
print(df.head())

# Step 4: Data Cleaning

# Remove duplicates
df.drop_duplicates(inplace=True)

# Handle missing values
df.fillna(method='ffill', inplace=True)

# Convert date column
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Convert numeric columns
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')

# Drop remaining invalid rows
df.dropna(inplace=True)

# Save cleaned data
df.to_excel("Cleaned_Sales_Data.xlsx", index=False)

print("\nData cleaning completed. Cleaned file saved!")

# Step 5: Data Validation

print("\nBasic Statistics:")
print(df.describe())

# Outlier detection using IQR
Q1 = df['Sales'].quantile(0.25)
Q3 = df['Sales'].quantile(0.75)
IQR = Q3 - Q1

outliers = df[(df['Sales'] < (Q1 - 1.5*IQR)) | (df['Sales'] > (Q3 + 1.5*IQR))]
print("\nOutliers detected:", outliers.shape[0])

# Step 6: Exploratory Data Analysis

# Total sales by product
product_sales = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)
print("\nTotal Sales by Product:\n")
print(product_sales)

# Monthly sales trend
monthly_sales = df.groupby(df['Date'].dt.to_period('M'))['Sales'].sum()
print("\nMonthly Sales Trend:\n")
print(monthly_sales)

# Regional sales performance
region_sales = df.groupby('Region')['Sales'].sum()
print("\nSales by Region:\n")
print(region_sales)

# Product-wise quantity sold
product_quantity = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
print("\nTotal Quantity Sold by Product:\n")
print(product_quantity)

# Average sales per product
avg_sales = df.groupby('Product')['Sales'].mean().sort_values(ascending=False)
print("\nAverage Sales per Product:\n")
print(avg_sales)

# Sales statistics
sales_stats = df['Sales'].describe()
print("\nSales Statistical Summary:\n")
print(sales_stats)

# Quantity statistics
quantity_stats = df['Quantity'].describe()
print("\nQuantity Statistical Summary:\n")
print(quantity_stats)

# Pivot table
pivot = pd.pivot_table(df, values='Sales', index='Region', columns='Product', aggfunc='sum')
print("\nPivot Table - Sales by Region & Product:\n")
print(pivot)

# Correlation matrix
corr_matrix = df[['Sales', 'Quantity']].corr()
print("\nCorrelation Matrix (Sales vs Quantity):\n")
print(corr_matrix)

# Step 7: Customer Insights EDA

def customer_insights_eda(df):
    print("\n==============================")
    print(" CUSTOMER INSIGHTS ANALYSIS")
    print("==============================")

    # Customer Type analysis
    if "CustomerType" in df.columns:
        print("\nCustomer Type Distribution:\n\n", df["CustomerType"].value_counts())
        print("\nSales by Customer Type:\n", df.groupby("CustomerType")["Sales"].sum())

    # Store location analysis
    if "StoreLocation" in df.columns:
        print("\nSales by Store Location:\n\n", df.groupby("StoreLocation")["Sales"].sum())

    # Payment method analysis
    if "PaymentMethod" in df.columns:
        print("\nPayment Method Distribution:\n\n", df["PaymentMethod"].value_counts())
        print("\nSales by Payment Method:\n", df.groupby("PaymentMethod")["Sales"].sum())

    # Returned orders
    if "Returned" in df.columns:
        print("\nReturned Order Count:", df["Returned"].sum())
        print("Return Rate (%):", round(df["Returned"].mean() * 100, 2), "%")

    # Customer Name – Top customers
    if "CustomerName" in df.columns:
        print("\nTop 5 Customers by Total Sales:\n\n")
        print(df.groupby("CustomerName")["Sales"].sum().sort_values(ascending=False).head())

    # Region-level customer sales
    if "Region" in df.columns:
        print("\nCustomer Sales by Region:\n\n", df.groupby("Region")["Sales"].sum())

    print("\nCustomer Insights EDA Completed.")

# call the function
customer_insights_eda(df)


# Step 8: Visualizations

sns.set(style="whitegrid")

# 1. Top Product Sales
plt.figure(figsize=(10,6))
sns.barplot(x=product_sales.index, y=product_sales.values)
plt.xticks(rotation=45)
plt.title("Top Products by Sales")
plt.savefig("Top_Products.png")
plt.show()

# 2. Monthly Trend
plt.figure(figsize=(10,6))
monthly_sales.plot(marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("Monthly_Trend.png")
plt.show()

# 3. Region Performance
plt.figure(figsize=(8,6))
sns.barplot(x=region_sales.index, y=region_sales.values)
plt.title("Sales by Region")
plt.savefig("Regional_Sales.png")
plt.show()

# 4. Scatter: Sales vs Quantity
plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x='Quantity', y='Sales')
plt.title("Quantity vs Sales")
plt.savefig("Sales_vs_Quantity.png")
plt.show()

# 5. Heatmap (Region vs Product)
plt.figure(figsize=(12,6))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="Blues")
plt.title("Region vs Product Sales Heatmap")
plt.savefig("Heatmap_Region_Product.png")
plt.show()

# Step 9: Insights & Recommendations

print("\n--- Insights & Recommendations ---")
print("1. Best-selling products:", product_sales.index[:3].tolist())
print("2. Highest sales months:", monthly_sales.sort_values(ascending=False).index[:3].tolist())
print("3. Top performing regions:", region_sales.sort_values(ascending=False).index[:3].tolist())
print("4. Outliers found in sales:", outliers.shape[0])
print("5. Visualizations have been saved as image files.")
