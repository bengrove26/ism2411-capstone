"""
ISM2411 Capstone — [Your Dataset] Analysis
Author: Ben Grove
Date:   12/06/26

Business Questions:
  1. Do corporate customers place bigger orders than consumers?
  2. [Your question 2]
  3. [Your question 3]

AI Disclosure: [What, if anything, you used AI for]
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── 1. LOAD ───────────────────────────────────────────────────
DATA_FILE = "data/capstone_retail.csv" # My retail file
df = pd.read_csv(DATA_FILE) # Opens the file as a table
print("Raw shape:", df.shape) # Prints the original shape
print(df.head()) # Shows the first 5 rows
df.info() # Sees what data is in each column
print(df.isnull().sum()) # Checks for missing values in each column

# ── 2. CLEAN ──────────────────────────────────────────────────

df.columns = df.columns.str.lower().str.replace(" ", "_") # Makes the column names lowercase and uses underscores

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce") # Makes my dates into datetime 

df = df.dropna(subset=["order_date"]) # Deletes the rows with no order date because we don't know when it happened

# Fix unit_price: strip "$" and ",", convert to float
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False) # Removes the $ sign
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False).astype(float) # Converts unit_price to float

# Exclude returns (negative unit_price)
# Reason: question focuses on forward sales; returns analyzed separately
df = df[df["unit_price"] >= 0]

# Remove impossible values that describe() reveals
# Reason: a quantity of 9999 is a placeholder someone typed, not a real order
df = df[df["quantity_sold"] != 9999]

# Fill missing quantity_sold with median (low %, aggregate impact minimal)
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].median())

# Fix category typos: case and spaces first, then the misspellings
# that value_counts() shows
df["product_category"] = df["product_category"].str.strip().str.title()
df["product_category"] = df["product_category"].replace(
    {"Electronix": "Electronics", "Furnitu Re": "Furniture"}
)

# Remove duplicates
df = df.drop_duplicates()
print("Clean shape:", df.shape)

# ── 3. DERIVED COLUMNS ────────────────────────────────────────
df["revenue"] = df["unit_price"] * df["quantity_sold"]
df["month"] = df["order_date"].dt.month
df["quarter"] = df["order_date"].dt.quarter

# ── 4. DESCRIPTIVE SUMMARY ───────────────────────────────────
print("\nDescriptive stats (clean):")
print(df.describe())
print("\nRevenue by region:")
print(df.groupby("region")["revenue"].sum().sort_values(ascending=False))

# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────
# Do corporate customers place bigger orders than consumers?
corporate = df[df["customer_segment"] == "Corporate"]
consumer = df[df["customer_segment"] == "Consumer"]
corporate["quantity_sold"].mean()
consumer["quantity_sold"].mean()
plt.title("Quantity Sold by Customer Type")
plt.xlabel("Customer Type")
plt.ylabel("Quantity Sold")
plt.bar(["Corporate", "Consumer"], [corporate["quantity_sold"].mean(), consumer["quantity_sold"].mean()])
plt.tight_layout()
plt.savefig("quantity_sold_by_customer.png", dpi=150)
plt.show()
# On average corporate orders are larger than consumer orders by almost double.

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# [State your question]
# [Analysis + chart]

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# [State your question]
# [Analysis + chart]

# ── 8. SAVE CLEAN DATA ────────────────────────────────────────
df.to_csv("data/clean_data.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")