
import pandas as pd

data = {
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Price": [55000, 20000, 15000],
    "Quantity": [3, 5, 2]
}

df = pd.DataFrame(data)

# Products with price greater than 20000
expensive = df[df["Price"] > 20000]

print("Expensive Products:")
print(expensive)

# Products with quantity greater than 2
high_quantity = df[df["Quantity"] > 2]

print("\nHigh Quantity Products:")
print(high_quantity)
