import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")
df["revenue"] = df["price"] * df["quantity"]
df["price_per_unit_share"] = df["price"] / df["price"].sum()
total_revenue = df["revenue"].sum()
print(df)
print("Total revenue:", total_revenue)
print("Average price:", df["price"].mean())

fig, axes = plt.subplots(1, 3, figsize=(15, 4))
axes[0].bar(df["product"], df["revenue"], color="steelblue")
axes[0].set_title("Revenue per Product (Bar)")
axes[1].pie(df["revenue"], labels=df["product"], autopct="%1.1f%%")
axes[1].set_title("Revenue Share (Pie)")
axes[2].plot(df["product"], df["quantity"], "--o", color="green")
axes[2].set_title("Quantity Sold (Line)")
plt.tight_layout()
plt.show()
