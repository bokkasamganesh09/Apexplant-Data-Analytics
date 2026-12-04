import pandas as pd
from pathlib import Path

# STEP 1: Load the dataset
BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "data" / "Sample - Superstore.csv"

df = pd.read_csv(file_path, encoding="latin1")

# STEP 2: Display first 5 rows
print("\nFIRST 5 ROWS:")
print(df.head())

# STEP 3: Display dataset shape
print("\nDATASET SHAPE:")
print(df.shape)

# STEP 4: Display column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# STEP 5: Display dataset information
print("\nDATASET INFORMATION:")
df.info()

# STEP 6: Check missing values
print("\nMISSING VALUES BY COLUMN:")
print(df.isnull().sum())

print("\nTOTAL MISSING VALUES:")
print(df.isnull().sum().sum())


# STEP 7: Check duplicate records

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# STEP 8: Remove duplicate records

before_count = len(df)

df = df.drop_duplicates()

after_count = len(df)

removed_count = before_count - after_count

print("\nDUPLICATE REMOVAL SUMMARY:")
print("Before removing duplicates:", before_count)
print("After removing duplicates:", after_count)
print("Total duplicates removed:", removed_count)



# STEP 9: Fix date data types

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

print("\nUPDATED DATA TYPES:")
print(df.dtypes)


# STEP 10: Convert categorical columns

categorical_columns = [
    "Ship Mode",
    "Segment",
    "Country",
    "Region",
    "Category",
    "Sub-Category"
]

for column in categorical_columns:
    df[column] = df[column].astype("category")

print("\nFINAL DATA TYPES:")
print(df.dtypes)

print("\nUPDATED MEMORY USAGE:")
print(df.memory_usage(deep=True).sum())



# STEP 11: Detect outliers using IQR method

columns = ["Sales", "Profit", "Discount"]

for column in columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_bound) |
        (df[column] > upper_bound)
    ]

    print(f"\nOutlier analysis for {column}:")
    print("Q1:", Q1)
    print("Q3:", Q3)
    print("IQR:", IQR)
    print("Lower Bound:", lower_bound)
    print("Upper Bound:", upper_bound)
    print("Number of Outliers:", len(outliers))



    # STEP 12: Inspect potential outliers

for column in columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_bound) |
        (df[column] > upper_bound)
    ]

    print(f"\nOUTLIER DETAILS: {column}")
    print("Minimum value:", df[column].min())
    print("Maximum value:", df[column].max())
    print("First 5 outlier values:")
    print(outliers[column].head())



    # STEP 13: Handle potential outliers

# IQR method was used to identify potential outliers
# Sales, Profit, and Discount were inspected.
# These values may represent genuine business transactions.
# Therefore, no rows were removed or capped.

print("\nOutlier handling completed.")
print("No valid business transactions were removed.")
print("Final dataset shape:", df.shape)



# STEP 14: Save cleaned dataset

output_file = BASE_DIR / "data" / "cleaned_superstore.csv"

df.to_csv(output_file, index=False)

print("\nCleaned dataset saved successfully!")
print("File location:", output_file)




# STEP 15: Statistical Summary

print("\n========== DATASET INFORMATION ==========")
df.info()

print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe())

print("\n========== CATEGORICAL SUMMARY ==========")
print(df.describe(include="category"))





# STEP 16: Create Histograms

import matplotlib.pyplot as plt

numerical_columns = ["Sales", "Quantity", "Discount", "Profit"]

df[numerical_columns].hist(
    figsize=(12, 8),
    bins=30,
    edgecolor="black"
)

plt.suptitle("Distribution of Numerical Variables")
plt.tight_layout()


# Save histogram chart
output_folder = BASE_DIR / "reports" / "figures"
output_folder.mkdir(parents=True, exist_ok=True)

plt.savefig(
    output_folder / "histograms.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()




# STEP 17: Create Boxplots

import matplotlib.pyplot as plt

numerical_columns = ["Sales", "Quantity", "Discount", "Profit"]

plt.figure(figsize=(12, 8))

for i, column in enumerate(numerical_columns, 1):
    plt.subplot(2, 2, i)

    plt.boxplot(df[column])

    plt.title(f"Boxplot of {column}")
    plt.ylabel(column)
    plt.grid(True)

plt.suptitle("Boxplots of Numerical Variables")
plt.tight_layout()

# Save boxplots
output_folder = BASE_DIR / "reports" / "figures"
output_folder.mkdir(parents=True, exist_ok=True)

plt.savefig(
    output_folder / "boxplots.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()





# STEP 18: Create Bar Charts

import matplotlib.pyplot as plt

# 1. Sales by Category
category_sales = df.groupby(
    "Category", observed=True
)["Sales"].sum().sort_values(ascending=False)

# 2. Sales by Region
region_sales = df.groupby(
    "Region", observed=True
)["Sales"].sum().sort_values(ascending=False)

# 3. Sales by Segment
segment_sales = df.groupby(
    "Segment", observed=True
)["Sales"].sum().sort_values(ascending=False)

# Create three bar charts
fig, axes = plt.subplots(1, 3, figsize=(16, 6))

category_sales.plot(kind="bar", ax=axes[0])
axes[0].set_title("Sales by Category")
axes[0].set_ylabel("Total Sales")
axes[0].tick_params(axis="x", rotation=45)

region_sales.plot(kind="bar", ax=axes[1])
axes[1].set_title("Sales by Region")
axes[1].set_ylabel("Total Sales")
axes[1].tick_params(axis="x", rotation=45)

segment_sales.plot(kind="bar", ax=axes[2])
axes[2].set_title("Sales by Segment")
axes[2].set_ylabel("Total Sales")
axes[2].tick_params(axis="x", rotation=45)

plt.suptitle("Sales Analysis")
plt.tight_layout()

# Save chart
output_folder = BASE_DIR / "reports" / "figures"
output_folder.mkdir(parents=True, exist_ok=True)

plt.savefig(
    output_folder / "bar_charts.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Print sales summaries
print("\nSales by Category:")
print(category_sales)

print("\nSales by Region:")
print(region_sales)

print("\nSales by Segment:")
print(segment_sales)





# STEP 19: Correlation Heatmap

import matplotlib.pyplot as plt
import seaborn as sns

# Select numerical columns for analysis
numerical_columns = [
    "Sales",
    "Quantity",
    "Discount",
    "Profit"
]

# Calculate correlation
correlation_matrix = df[numerical_columns].corr()

# Create heatmap
plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Heatmap of Superstore Data")
plt.tight_layout()

# Save heatmap
output_folder = BASE_DIR / "reports" / "figures"
output_folder.mkdir(parents=True, exist_ok=True)

plt.savefig(
    output_folder / "correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nCorrelation Matrix:")
print(correlation_matrix)






# STEP 21: Monthly Sales Trend

monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum()

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

# Save the chart
output_folder = BASE_DIR / "reports" / "figures"
output_folder.mkdir(parents=True, exist_ok=True)

plt.savefig(
    output_folder / "monthly_sales_trend.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("MONTHLY SALES:")
print(monthly_sales)




# STEP 22: Five Key Business Insights

print("\n========== KEY BUSINESS INSIGHTS ==========")

# 1. Total Sales
total_sales = df["Sales"].sum()
print("1. Total Sales:", round(total_sales, 2))

# 2. Total Profit
total_profit = df["Profit"].sum()
print("2. Total Profit:", round(total_profit, 2))

# 3. Best Performing Category
category_sales = df.groupby(
    "Category", observed=True
)["Sales"].sum().sort_values(ascending=False)

print("3. Best Sales Category:")
print(category_sales)

# 4. Best Performing Region
region_sales = df.groupby(
    "Region", observed=True
)["Sales"].sum().sort_values(ascending=False)

print("4. Best Sales Region:")
print(region_sales)

# 5. Most Profitable Sub-Category
subcategory_profit = df.groupby(
    "Sub-Category", observed=True
)["Profit"].sum().sort_values(ascending=False)

print("5. Most Profitable Sub-Category:")
print(subcategory_profit.head())



# STEP 23: BUSINESS INSIGHTS
#
# 1. Total sales reached $2,297,200.86.
#
# 2. Total profit reached $286,397.02.
#
# 3. Technology was the highest sales-generating
#    category with $836,154.03.
#
# 4. The West region achieved the highest sales
#    with $725,457.82.
#
# 5. Copiers was the most profitable sub-category,
#    generating $55,617.82 in profit.
