
# Reflection 1:
# A boolean filter basically lets you pick out certain rows based on what
# you're looking for. For example, I can use it to only see sales from the South.

# Reflection 2:
# df["revenue"] gives you just the revenue column by itself.
# df[["revenue"]] keeps it as a DataFrame instead of a Series.

# Reflection 3:
# I would use pandas because it makes working with a lot of data easier.
# Instead of going through thousands of rows in Excel, you can get the
# information you need much faster.

import pandas as pd

# Exercise 1: Load the data
df = pd.read_csv("data/retail_sales.csv")

print("EXERCISE 1: LOAD THE DATA")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2: Filter by region
south = df[df["region"] == "South"]

print("\nEXERCISE 2: FILTER BY REGION")
print(len(south))
print(south.head())

# Exercise 3: Top 5 by revenue
top_five = df.sort_values("revenue", ascending=False).head(5)

print("\nEXERCISE 3: TOP 5 BY REVENUE")
print(top_five)

# Exercise 4: Two-condition filter
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]

print("\nEXERCISE 4: TWO-CONDITION FILTER")
print(len(big_south))
print(big_south.head())

# Exercise 5: New column
df["per_unit"] = df["revenue"] / df["quantity"]

print("\nEXERCISE 5: NEW COLUMN")
print(df.head())
print("Mean per-unit price:", df["per_unit"].mean())

# Exercise 6: Unique values
print("\nEXERCISE 6: UNIQUE VALUES")
print(df["region"].unique())
print(df["region"].value_counts())

# Exercise 7: Select columns
selected = df[["region", "product", "revenue"]]

print("\nEXERCISE 7: SELECT COLUMNS")
print(selected.shape)

# Exercise 8: Save
df.to_csv("data/explored.csv", index=False)

print("\nEXERCISE 8: SAVE")
print("Saved data/explored.csv")
