import pandas as pd

data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Keyboard", "Laptop"],
    "Price": [55000, 20000, None, 5000, 55000],
    "Quantity": [3, 5, 2, None, 3]
}

df = pd.DataFrame(data)

print("Original Business Data:")
print(df)

# Step 1: Fill missing values
df["Price"] = df["Price"].fillna(df["Price"].median())
df["Quantity"] = df["Quantity"].fillna(0)

# Step 2: Remove duplicate records
df = df.drop_duplicates()

# Step 3: Rename columns
df = df.rename(columns={
    "Product": "Product_Name",
    "Price": "Unit_Price",
    "Quantity": "Stock_Quantity"
})

# Step 4: Calculate revenue
df["Revenue"] = df["Unit_Price"] * df["Stock_Quantity"]

print("\nCleaned Business Data:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nTotal Revenue:", df["Revenue"].sum())