import pandas as pd

df = pd.read_csv("sales_data.csv")

df["Revenue"] = df["Price"] * df["Quantity"]

top_product = df.loc[df["Revenue"].idxmax()]
low_product = df.loc[df["Revenue"].idxmin()]

print("BUSINESS INSIGHTS")

print("\nTotal Revenue:", df["Revenue"].sum())

print("Top Product:", top_product["Product"])

print("Highest Revenue:", top_product["Revenue"])

print("Lowest Revenue Product:", low_product["Product"])

print("Average Revenue:", df["Revenue"].mean())

print("\nRecommendation:")

if top_product["Revenue"] > df["Revenue"].mean():
    print("Focus on promoting the top-performing product.")