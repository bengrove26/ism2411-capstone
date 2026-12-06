"""
ISM2411 Capstone — [Your Dataset] Analysis
Author: Ben Grove
Date:   12/06/26

Business Questions:
  1. Do corporate customers place bigger orders than consumers?
  2. [Your question 2]
  3. [Your question 3]

AI Disclosure: I used AI to help figure out why github commits were not showing up in my repository. 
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

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False) # Removes the $ sign
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False).astype(float) # Converts unit_price to float

df = df[df["unit_price"] >= 0] # Keep only positive prices

df = df[df["quantity_sold"] != 9999] # Removed this value because it is most likely a placeholder

df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].median()) # Filled in missing quantity_sold with median

df["product_category"] = df["product_category"].str.strip().str.title() # Clean up category names
df["product_category"] = df["product_category"].replace(
    {"Electronix": "Electronics", "Furnitu Re": "Furniture"}
) # Fixed typos in categories

df = df.drop_duplicates() # Got rid of all the duplicates
print("Clean shape:", df.shape) # Shows the clenaed shape

# ── 3. DERIVED COLUMNS ────────────────────────────────────────
df["revenue"] = df["unit_price"] * df["quantity_sold"] # Added revenue column 
df["month"] = df["order_date"].dt.month # Added a month column
df["quarter"] = df["order_date"].dt.quarter # Added a quarter column 

# ── 4. DESCRIPTIVE SUMMARY ───────────────────────────────────
print("\nDescriptive stats (clean):") # Prints a title for the summary of the data
print(df.describe()) # Shows the stats like avg, min, max, etc.
print("\nRevenue by region:") # Prints a title for the revenue by region
print(df.groupby("region")["revenue"].sum().sort_values(ascending=False)) # Sorts revenue by region and displays it

# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────
# Do corporate customers place bigger orders than consumers?
corporate = df[df["customer_segment"] == "Corporate"] # Gets corporate orders
consumer = df[df["customer_segment"] == "Consumer"] # Gets consumer orders
print("Corporate avg. quantity: ", corporate["quantity_sold"].mean()) # Prints corporate avg quantity
print("Consumer avg. quantity: ", consumer["quantity_sold"].mean()) # Prints consumer avg
plt.title("Quantity Sold by Customer Type") # Creates the title
plt.xlabel("Customer Type") # Creates x-axis label
plt.ylabel("Quantity Sold") # Creates y-axis label
plt.bar(["Corporate", "Consumer"], [corporate["quantity_sold"].mean(), consumer["quantity_sold"].mean()]) # Plots the bars for the chart
plt.tight_layout() # Adjusts layout so it is legible
plt.savefig("quantity_sold_by_customer.png", dpi=150) # Saves the chart
plt.show() # Shows the chart
# On average corporate orders are larger than consumer orders by over double.

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# [State your question]
# [Analysis + chart]

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# [State your question]
# [Analysis + chart]

# ── 8. SAVE CLEAN DATA ────────────────────────────────────────
df.to_csv("data/clean_data.csv", index=False) # Saves clean data
print("\nCapstone complete. Clean data saved to data/clean_data.csv") # Prints done message