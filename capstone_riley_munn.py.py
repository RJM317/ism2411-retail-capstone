# import pandas as pd
# df = pd.read_csv("data/capstone_retail (1).csv")
# print(df.shape)
# print(df.head())
# print("\nInfo:")
# df.info()

# print("\nMissing Values:")
# print(df.isnull().sum())

# print("\nDescriptive Statistics:")
# print(df.describe())

# print("\nProduct Categories:")
# print(df["Product Category"].value_counts())

# print("Duplicate Rows:")
# print(df.duplicated().sum())

# print(df["Unit Price"].str.contains("-", na=False).sum())

#  Module 13 Inspection Notes

#  1. 17 missing Order Date values

#  2. 134 missing Region values

#  3. 107 missing Quantity Sold values

#  4. Order Date stored as text

#  5. Unit Price stored as text

#  6. Negative Unit Price values present

#  7. Quantity Sold contains impossible values such as 9999

#  8. Product Category contains capitalization inconsistencies

#  9. Product Category contains extra spaces

#  10. Product Category contains misspellings:
#      - Electronix
#      - furnitu re

#  11. Dataset contains 40 duplicate rows


"""
ISM2411 Capstone — Retail Store Sales Analysis
Author: Riley Munn
Date: [Submission Date]

Business Questions:
1. Are there times of the year where sales are noticeably higher or lower? If so, which season generates the most revenue?

2. Are a few large purchases responsible for a big share of the total revenue?

3. Are the more frequently purchased categories also the most profitable?

4. Are returned products spread evenly across categories, or are they concentrated in a few specific areas?

AI Disclosure:
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ──────────────────────────────────────────────
#  LOAD DATA
# ──────────────────────────────────────────────

DATA_FILE = "data/capstone_retail (1).csv"

df = pd.read_csv(DATA_FILE)

print("Raw shape:", df.shape)
print(df.head())

print("\nInfo:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDescriptive Statistics:")
print(df.describe())

print("\nProduct Categories:")
print(df["Product Category"].value_counts())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Keep copy for return analysis
df_original = df.copy()

# ──────────────────────────────────────────────
# 2. CLEAN DATA
# ──────────────────────────────────────────────

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Standardize original dataframe too
df_original.columns = (
    df_original.columns.str.lower().str.replace(" ", "_")
)

# Drop missing order dates
# Reason: cannot analyze a sale without a date
df = df.dropna(subset=["order_date"])

# Convert dates
df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="coerce"
)

# Clean unit_price
df["unit_price"] = (
    df["unit_price"]
      .str.replace("$", "", regex=False)
      .str.replace(",", "", regex=False)
)

df["unit_price"] = pd.to_numeric(
    df["unit_price"],
    errors="coerce"
)

# Remove impossible quantities
df = df[df["quantity_sold"] != 9999]

# Fill missing quantities
df["quantity_sold"] = (
    df["quantity_sold"]
      .fillna(df["quantity_sold"].median())
)

# Fill missing regions
df["region"] = df["region"].fillna("Unknown")

# Fix category formatting
df["product_category"] = (
    df["product_category"]
      .str.strip()
      .str.title()
)

# Fix misspellings
df["product_category"] = (
    df["product_category"]
      .replace({
          "Electronix": "Electronics",
          "Furnitu Re": "Furniture"
      })
)

# Remove duplicates
df = df.drop_duplicates()

print("Clean shape:", df.shape)

# ──────────────────────────────────────────────
#  DERIVED COLUMNS
# ──────────────────────────────────────────────

df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
)

df["month"] = df["order_date"].dt.month

os.makedirs("charts", exist_ok=True)

# ──────────────────────────────────────────────
#  DESCRIPTIVE SUMMARY
# ──────────────────────────────────────────────

print("\nClean Data Summary")
print(df.describe())

# ──────────────────────────────────────────────
#  BUSINESS QUESTION 1
# ──────────────────────────────────────────────
# Are there times of the year where sales are noticeably
# higher or lower? Which season generates the most revenue?

# ANALYSIS CODE HERE

# CHART CODE HERE

# Finding:
# Write finding after reviewing results

# ──────────────────────────────────────────────
#  BUSINESS QUESTION 2
# ──────────────────────────────────────────────
# Are a few large purchases responsible for a big share
# of total revenue?

# ANALYSIS CODE HERE

# CHART CODE HERE

# Finding:
# Write finding after reviewing results

# ──────────────────────────────────────────────
# 7. BUSINESS QUESTION 3
# ──────────────────────────────────────────────
# Are the more frequently purchased categories
# also the most profitable?

# ANALYSIS CODE HERE

# CHART CODE HERE

# Finding:
# Write finding after reviewing results

# ──────────────────────────────────────────────
# 8. BUSINESS QUESTION 4
# ──────────────────────────────────────────────
# Are returned products spread evenly across
# categories, or concentrated in specific areas?

# ANALYSIS CODE HERE

# CHART CODE HERE

# Finding:
# Write finding after reviewing results

# ──────────────────────────────────────────────
# 9. SAVE CLEAN DATA
# ──────────────────────────────────────────────

df.to_csv(
    "data/clean_data.csv",
    index=False
)

print(
    "\nCapstone complete. Clean data saved to "
    "data/clean_data.csv"
)
