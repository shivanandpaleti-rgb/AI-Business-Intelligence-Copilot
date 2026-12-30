
import sqlite3

connection = sqlite3.connect("business.db")
cursor = connection.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    Product TEXT,
    Price INTEGER,
    Quantity INTEGER
)
""")

# Reset practice data
cursor.execute("DELETE FROM sales")

sales_data = [
    ("Laptop", 55000, 3),
    ("Mobile", 20000, 5),
    ("Tablet", 15000, 2),
    ("Keyboard", 5000, 4)
]

cursor.executemany(
    "INSERT INTO sales VALUES (?, ?, ?)",
    sales_data
)

connection.commit()

# Display products from highest to lowest price
cursor.execute("""
SELECT * FROM sales
ORDER BY Price DESC
""")

results = cursor.fetchall()

print("Products sorted by price:")

for row in results:
    print(row)

connection.close()
