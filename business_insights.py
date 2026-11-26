
import pandas as pd

# Load sales dataset
df = pd.read_csv("cleaned_sales_data.csv")

# Total sales
total_sales = df["Sales"].sum()

# Highest sales region
region_sales = df.groupby("Region")["Sales"].sum()
best_region = region_sales.idxmax()

# Best selling product
product_sales = df.groupby("Product")["Sales"].sum()
best_product = product_sales.idxmax()

# Highest sales month
df["Date"] = pd.to_datetime(df["Date"])
monthly_sales = df.groupby(
    df["Date"].dt.month_name()
)["Sales"].sum()

best_month = monthly_sales.idxmax()

# Best category
category_sales = df.groupby("Category")["Sales"].sum()
best_category = category_sales.idxmax()

# Display business insights
print("===== BUSINESS INSIGHTS =====")

print("Total Sales:", total_sales)
print("Best Sales Region:", best_region)
print("Best Selling Product:", best_product)
print("Highest Sales Month:", best_month)
print("Top Sales Category:", best_category)

print("\n===== ANALYSIS COMPLETED =====")
