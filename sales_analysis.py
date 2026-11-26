
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("sales_data.csv")

# Display original data
print("ORIGINAL DATA")
print(df)

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing values
df = df.dropna()

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Create Month column
df["Month"] = df["Date"].dt.month_name()

# Cleaned data
print("\nCLEANED DATA")
print(df)

# Save cleaned data
df.to_csv("cleaned_sales_data.csv", index=False)

print("\nCleaned data saved successfully!")

