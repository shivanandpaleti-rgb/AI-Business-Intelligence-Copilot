
def greet():
    print("Welcome to Business Intelligence Copilot!")

greet()


def calculate_total(price, quantity):
    total = price * quantity
    print("Total Sales:", total)

calculate_total(5000, 3)


def calculate_sales(price, quantity):
    total = price * quantity
    return total

sales = calculate_sales(2000, 5)

print("Returned Sales:", sales)
print("Sales After Adding 1000:", sales + 1000)
