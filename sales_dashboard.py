
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("cleaned_sales_data.csv")

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Monthly sales
monthly_sales = df.groupby(
    df["Date"].dt.strftime("%b")
)["Sales"].sum()

# Region wise sales
region_sales = df.groupby("Region")["Sales"].sum()

# Category wise sales
category_sales = df.groupby("Category")["Sales"].sum()

# Create dashboard
plt.figure(figsize=(15, 5))

# Chart 1: Monthly Sales
plt.subplot(1, 3, 1)
sns.lineplot(
    x=monthly_sales.index,
    y=monthly_sales.values,
    marker="o"
)
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

# Chart 2: Region Sales
plt.subplot(1, 3, 2)
sns.barplot(
    x=region_sales.index,
    y=region_sales.values
)
plt.title("Region Wise Sales")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.xticks(rotation=30)

# Chart 3: Category Sales
plt.subplot(1, 3, 3)
plt.pie(
    category_sales.values,
    labels=category_sales.index,
    autopct="%1.1f%%"
)
plt.title("Category Wise Sales")

plt.tight_layout()
plt.savefig("sales_dashboard.png")
plt.show()

# Display summary
print("SALES DASHBOARD SUMMARY")
print("Total Sales:", df["Sales"].sum())
print("\nMonthly Sales:")
print(monthly_sales)
print("\nRegion Wise Sales:")
print(region_sales)
print("\nCategory Wise Sales:")
print(category_sales)

print("\nDashboard created successfully!")
