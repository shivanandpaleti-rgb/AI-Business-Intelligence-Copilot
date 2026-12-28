import pandas as pd

data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Keyboard"],
    "Price": [55000, 20000, 15000, 5000],
    "Quantity": [3, 5, 2, 4]
}

df = pd.DataFrame(data)

print("Original Column Names:")
print(df.columns)

# Rename columns
df = df.rename(columns={
    "Product": "Product_Name",
    "Price": "Unit_Price",
    "Quantity": "Stock_Quantity"
})

print("\nUpdated Column Names:")
print(df.columns)

print("\nUpdated Business Data:")
print(df)