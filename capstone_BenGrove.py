"""
ISM2411 Capstone — Retail Sales Analysis
Author: Ben Grove
Date:   12/06/26

Business Questions:
  1. Do corporate customers place bigger orders than consumers?
  2. Which quarter brings in the most revenue, and is it the same for every category?
  3. Do weekends have bigger orders than weekdays?

AI Disclosure: I used AI to help figure out why github commits were not showing up in my repository, find business questions, find a mistake in my cleaned data related to the datetime, and help me with the use of seaborn charting.  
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

df.columns = df.columns.str.lower().str.replace(" ", "_") # Makes the column names lowercase and uses underscores so column names are consistent and easy to type

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce") # Makes my dates into datetime so I can group sales by quarter and day 

df = df.dropna(subset=["order_date"]) # Deletes the rows with no order date because we don't know when it happened

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False) # Removes the $ sign so I can do math with prices to get revenue
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False).astype(float) # Converts unit_price to float so I can multiply with quantity

df = df[df["unit_price"] >= 0] # Keep only positive prices because negative prices are returns, and I'm only looking at sales

df = df[df["quantity_sold"] != 9999] # Removed this value because it is most likely a placeholder and 9999 would raise the averages

df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].median()) # Filled in missing quantity_sold with median so it keeps those sales, and the median isn't thrown off by outliers

df["product_category"] = df["product_category"].str.strip().str.title() # Clean up category names so one category isn't counted as two
df["product_category"] = df["product_category"].replace(
    {"Electronix": "Electronics", "Furnitu Re": "Furniture"}
) # Fixed typos in categories so they match correctly

df = df.drop_duplicates() # Got rid of all the duplicates so so the same sale isn't counted twice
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
plt.savefig("charts/quantity_sold_by_customer.png", dpi=150) # Saves the chart
plt.show() # Shows the chart
# On average corporate orders are 5.36 and larger than consumer orders which is 2.56.

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# Which quarter brings in the most revenue, and is it the same for every category?
quarter_revenue = df.groupby("quarter")["revenue"].sum() # Sums revenue by quarter
print("Revenue by quarter:") # Prints title
print(quarter_revenue) # Shows revenue by quarter
for category in df["product_category"].dropna().unique(): # Loops through each of the categories
    one_category = df[df["product_category"] == category] # Takes one category and its orders
    print("\n" + category) # Prints category name
    print(one_category.groupby("quarter")["revenue"].sum().sort_values(ascending=False)) # Shows revenue by quarter for this category

plt.bar(["Q1", "Q2", "Q3", "Q4"], quarter_revenue) # PLots a bar for each quarter
plt.title("Revenue by Quarter") # Creates title
plt.xlabel("Quarter") # Creates x-axis label
plt.ylabel("Revenue") # Creates y-axis label
plt.tight_layout() # Adjusts layout
plt.savefig("charts/revenue_by_quarter.png", dpi=150) # Saves chart
plt.show() # Shows the chart
# Q4 has the most revenue overall at $611,472.80 and is the highest quarterfor all categories except Sporting Goods which is Q2 and Toys which is also Q2.

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# Do weekends have bigger orders than weekdays?
df["day"] = df["order_date"].dt.dayofweek # Gets day of week
weekday = df[df["day"] < 5] # Gets orders for Monday-Friday
weekend = df[df["day"] >= 5] # Gets orders for Saturday and Sunday
weekday_avg = weekday["quantity_sold"].mean() # Gets weekday avg quantity sold
weekend_avg = weekend["quantity_sold"].mean() # Gets weekend avg quantity sold
print("Weekday avg: ", weekday_avg) # Prints weekday avg
print("Weekend avg: ", weekend_avg) # Prints weekend avg

sns.barplot(x=["Weekday", "Weekend"], y=[weekday_avg, weekend_avg]) # Plots the bars for the Seaborn chart
plt.title("Average Order Size: Weekday vs Weekend") # Creates the title
plt.xlabel("Type of Day") # Creates x-axis label
plt.ylabel("Avg Quantity Sold") # Creates y-axis label
plt.tight_layout() # Adjusts layout
plt.savefig("charts/weekday_vs_weekend.png", dpi=150) # Saves the chart
plt.show() # Shows the chart
# Weekends have an average order of 3.6 which is slightly higher than weekdays which has an average order of 3.42

# ── 8. SAVE CLEAN DATA ────────────────────────────────────────
df.to_csv("data/clean_data.csv", index=False) # Saves clean data
print("\nCapstone complete. Clean data saved to data/clean_data.csv") # Prints done message