sales = [5000, 7000, 3000, 9000, 6000]

total_sales = 0

for amount in sales:
    total_sales = total_sales + amount

average_sales = total_sales / len(sales)

print("Daily Sales:", sales)
print("Total Sales:", total_sales)
print("Average Sales:", average_sales)
print("Highest Sales:", max(sales))
print("Lowest Sales:", min(sales))