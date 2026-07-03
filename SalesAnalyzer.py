import pandas as pd
import numpy as np


df = pd.read_csv("sales_data.csv")


df["Total Sales"] = df["Quantity"] * df["Price"]

print("\n===== SALES DATA =====")
print(df)

print("\nTotal Revenue =", df["Total Sales"].sum())


print("Average Sale =", df["Total Sales"].mean())

print("\nHighest Selling Product")
print(df.loc[df["Total Sales"].idxmax()])


print("\nLowest Selling Product")
print(df.loc[df["Total Sales"].idxmin()])

print("\nCategory Wise Sales")
print(df.groupby("Category")["Total Sales"].sum())


print("\nTop Products")
print(df.sort_values("Total Sales", ascending=False))


df.to_csv("sales_report.csv", index=False)

print("\nReport Saved Successfully!")
