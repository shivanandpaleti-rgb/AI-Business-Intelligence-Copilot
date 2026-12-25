import day3_calculations

total = day3_calculations.calculate_total(5000, 3)

discount = day3_calculations.calculate_discount(total)

final_amount = total - discount

print("Total Sales:", total)
print("Discount:", discount)
print("Final Amount:", final_amount)