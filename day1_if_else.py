stock = int(input("Enter available stock: "))

if stock > 0:
    print("Product is Available")
else:
    print("Product is Out of Stock")


marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")