
def calculate_sales():
    sales = 15000
    print("Sales inside function:", sales)

calculate_sales()



company = "ABC Technologies"

def show_company():
    print("Company Name:", company)

show_company()

print("Outside Function:", company)



sales = 10000

def update_sales():
    global sales
    sales = 20000

update_sales()

print("Updated Sales:", sales)
