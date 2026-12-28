
import pandas as pd

data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Keyboard"],
    "Price": [55000, None, 15000, 5000],
    "Quantity": [3, 5, None, 4]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Fill missing Price with 0
df["Price"] = df["Price"].fillna(0)

# Fill missing Quantity with 0
df["Quantity"] = df["Quantity"].fillna(0)

print("\nCleaned Data:")
print(df)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
