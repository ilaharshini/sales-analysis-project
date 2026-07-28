import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Load Dataset
# -----------------------------

file_path = "../dataset/train.csv"

df = pd.read_csv(file_path)

print(df.head())

# Dataset information
print(df.info())

print("Shape:", df.shape)


# -----------------------------
# Data Cleaning
# -----------------------------

print("Missing Values:")
print(df.isnull().sum())

# Fill missing Postal Code
df["Postal Code"] = df["Postal Code"].fillna(0)

print("After Cleaning:")
print(df.isnull().sum())


# Duplicate check
print("Duplicate rows:", df.duplicated().sum())


# Convert date columns
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)
df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True)


print(df.info())


# Save cleaned data
df.to_csv("../dataset/cleaned_sales_data.csv", index=False)

print("Cleaned dataset saved successfully!")


# -----------------------------
# Sales Analysis
# -----------------------------

# Total Sales
total_sales = df["Sales"].sum()

print("Total Sales:", total_sales)


# Category-wise Sales
category_sales = df.groupby("Category")["Sales"].sum()

print("\nCategory-wise Sales:")
print(category_sales)


# Region-wise Sales
region_sales = df.groupby("Region")["Sales"].sum()

print("\nRegion-wise Sales:")
print(region_sales)


# Top 10 Products
top_products = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)

print("\nTop 10 Products:")
print(top_products)


# Top 10 States
state_sales = df.groupby("State")["Sales"].sum().sort_values(ascending=False)

print("\nTop 10 States:")
print(state_sales.head(10))


# -----------------------------
# Visualizations
# -----------------------------

# 1. Category Sales Chart

plt.figure(figsize=(8,5))

category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("../output/category_sales.png")

plt.show()



# 2. Region Sales Chart

plt.figure(figsize=(8,5))

region_sales.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("../output/region_sales.png")

plt.show()



# 3. Monthly Sales Trend

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()


plt.figure(figsize=(10,5))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("../output/monthly_sales.png")

plt.show()



# 4. Top 10 States Chart

top_states = state_sales.head(10)


plt.figure(figsize=(10,6))

top_states.plot(kind="bar")

plt.title("Top 10 States by Sales")
plt.xlabel("State")
plt.ylabel("Sales")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("../output/top10_states_sales.png")

plt.show()



# 5. Top 10 Products Chart

plt.figure(figsize=(12,6))

top_products.plot(kind="bar")

plt.title("Top 10 Products by Sales")
plt.xlabel("Product Name")
plt.ylabel("Sales")

plt.xticks(rotation=90)
plt.tight_layout()

plt.savefig("../output/top10_products.png")

plt.show()


print("All charts saved successfully!")