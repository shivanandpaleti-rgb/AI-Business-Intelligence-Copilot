
import pandas as pd

data = {
    "Category": ["Electronics", "Electronics", "Furniture", "Furniture"],
    "Product": ["Laptop", "Mobile", "Chair", "Table"],
    "Sales": [55000, 20000, 5000, 10000]
}

df = pd.DataFrame(data)

# Calculate category-wise sales
category_sales = df.groupby("Category")["Sales"].sum()

print("Category-wise Sales:")
print(category_sales)

# Find total sales
print("\nTotal Sales:", df["Sales"].sum())
