
import pandas as pd

data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Keyboard"],
    "Price": [55000, None, 15000, 5000],
    "Quantity": [3, 5, None, 4]
}

df = pd.DataFrame(data)

print("Original Business Data:")
print(df)

print("\nMissing Values:")
print(df.isnull())

print("\nMissing Values Count:")
print(df.isnull().sum())
