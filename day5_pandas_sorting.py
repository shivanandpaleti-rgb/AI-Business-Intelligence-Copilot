
import pandas as pd

data = {
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Price": [55000, 20000, 15000],
    "Quantity": [3, 5, 2]
}

df = pd.DataFrame(data)

# Sort by price: highest to lowest
sorted_data = df.sort_values(by="Price", ascending=False)

print("Products Sorted by Price:")
print(sorted_data)

# Find the most expensive product
print("\nMost Expensive Product:")
print(sorted_data.iloc[0])
