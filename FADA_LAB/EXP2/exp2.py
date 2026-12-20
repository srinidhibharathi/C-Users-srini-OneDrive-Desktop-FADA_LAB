import pandas as pd
import numpy as np
# Load dataset
df = pd.read_csv("sales.csv")
print("Original Dataset:")
print(df)
# Inspect dataset
print("\nDataset Information:")
print(df.info())
print("\nDataset Description:")
print(df.describe())
# Handle missing values
df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].mean()
)
# Remove duplicates
df = df.drop_duplicates()
# Correct data types
df["Quantity"] = df["Quantity"].astype(int)
df["Price"] = df["Price"].astype(int)
# Calculate sales
df["Sales"] = df["Quantity"] * df["Price"]
print("\nCleaned Dataset:")
print(df)
# Filter data
print("\nFiltered Data:")
print(df[df["Sales"] > 100])
# Sort data
print("\nSorted Data:")
print(df.sort_values(by="Sales", ascending=False))
# Group and aggregate
print("\nCategory-wise Sales:")
print(df.groupby("Category")["Sales"].sum())
# NumPy vectorised calculation
quantity = np.array(df["Quantity"])
price = np.array(df["Price"])
result = quantity * price
print("\nNumPy Result:")
print(result)
# Python loop calculation
result2 = []
for i in range(len(df)):
    result2.append(
        df["Quantity"].iloc[i] * df["Price"].iloc[i]
    )
print("\nPython Loop Result:")
print(result2)

