# Business Sales Calculator

product = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity

if total >= 5000:
    discount = total * 0.10
elif total >= 2000:
    discount = total * 0.05
else:
    discount = 0

final_amount = total - discount

print("\n--- Sales Report ---")
print("Product:", product)
print("Total Sales:", total)
print("Discount:", discount)
print("Final Amount:", final_amount)

if final_amount >= 5000:
    print("High Value Sale")
else:
    print("Normal Sale")