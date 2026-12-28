
import pandas as pd

data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Keyboard"],
    "Sales": [55000, 20000, 15000, 5000]
}

df = pd.DataFrame(data)

print("Sales Statistics:")
print(df["Sales"].describe())
