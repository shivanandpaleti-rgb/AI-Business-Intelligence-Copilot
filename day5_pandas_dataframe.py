
import pandas as pd

data = {
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Price": [55000, 20000, 15000],
    "Quantity": [3, 5, 2]
}

df = pd.DataFrame(data)

print("Business Sales Data:")
print(df)

print("\nProduct Names:")
print(df["Product"])

print("\nTotal Quantity:", df["Quantity"].sum())
