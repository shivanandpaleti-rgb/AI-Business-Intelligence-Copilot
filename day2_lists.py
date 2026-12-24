#products = ["Laptop", "Mobile", "Tablet"]

#print(products)

products = ["Laptop", "Mobile", "Tablet"]

# Access list items
print("First Product:", products[0])
print("Second Product:", products[1])

# Add a new product
products.append("Keyboard")
print("Updated Products:", products)

# Remove a product
products.remove("Mobile")
print("After Removing:", products)

# Count products
print("Total Products:", len(products))