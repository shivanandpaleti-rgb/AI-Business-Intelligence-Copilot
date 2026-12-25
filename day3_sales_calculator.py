
def calculate_total(price, quantity):
    return price * quantity

def calculate_discount(total):
    if total >= 10000:
        return total * 0.10
    else:
        return 0

price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total = calculate_total(price, quantity)
discount = calculate_discount(total)
final_amount = total - discount

print("\n--- Sales Report ---")
print("Total Sales:", total)
print("Discount:", discount)
print("Final Amount:", final_amount)
