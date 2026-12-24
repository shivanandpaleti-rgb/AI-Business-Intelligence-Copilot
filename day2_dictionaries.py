product = {
    "name": "Laptop",
    "price": 55000,
    "quantity": 3
}

# Access values
print("Product Name:", product["name"])
print("Price:", product["price"])
print("Quantity:", product["quantity"])

# Update price
product["price"] = 60000

# Add a new key
product["brand"] = "Dell"

print("Updated Product:", product)