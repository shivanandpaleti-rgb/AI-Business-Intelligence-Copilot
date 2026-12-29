import pandas as pd

# Load business sales dataset
df = pd.read_csv("sales_data.csv")

print("Business Sales Dataset:")
print(df)

print("\nDataset Information:")
df.info()

print("\nNumber of Rows and Columns:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)