
file = open("sales_report.txt", "w")

file.write("Business Sales Report\n")
file.write("Product: Laptop\n")
file.write("Total Sales: 15000\n")

file.close()

print("Sales report saved successfully!")


file = open("sales_report.txt", "a")

file.write("Status: Completed\n")

file.close()

print("New data added successfully!")
