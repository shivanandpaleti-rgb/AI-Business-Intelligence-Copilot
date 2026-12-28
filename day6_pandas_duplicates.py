import pandas as pd

data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Keyboard", "Mobile"],
    "Price": [55000, 20000, 15000, 55000, 5000, 20000],
    "Quantity": [3, 5, 2, 3, 4, 5]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Identify duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated())

# Remove duplicate rows
df = df.drop_duplicates()

print("\nData After Removing Duplicates:")
print(df)

print("\nTotal Products After Cleaning:", len(df))