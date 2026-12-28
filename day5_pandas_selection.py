
import pandas as pd

data = {
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Price": [55000, 20000, 15000],
    "Quantity": [3, 5, 2]
}

df = pd.DataFrame(data)

# Select one column
print("Product Names:")
print(df["Product"])

# Select first row
print("\nFirst Row:")
print(df.iloc[0])

# Select first two rows
print("\nFirst Two Rows:")
print(df.iloc[0:2])

# Select a specific value
print("\nLaptop Price:", df.loc[0, "Price"])
