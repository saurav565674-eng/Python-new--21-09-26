import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
df = pd.read_csv(Path(__file__).with_name("sales.csv"))

df["Revenue"]=df["Quantity"]*df["Price"]
print(df)

cat_revenue=df.groupby("Category")["Revenue"].sum()
print(cat_revenue)

cat_revenue.plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)
plt.title("Category wise revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.show()

#pie chart
cat_qty=df.groupby("Category")["Quantity"].sum()
plt.pie(cat_qty,
        labels=cat_qty.index,
        autopct="%1.11f%%",
        startangle=90
        )
plt.title("category wise quantity sold")
plt.show()

plt.hist(
    df["Price"],
    bins=6,
    color="orange",
    edgecolor="green"
)
plt.title("distributiob of product price")
plt.xlabel("product price")
plt.ylabel("no.of product")
plt.show()

plt.scatter(
    df["Quantity"],
    df["Revenue"],
    
    color="green",
    s=80
)
plt.title("Quantity vs Revenue")
plt.xlabel("Quantity")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()


plt.plot(
    df["OrderID"],
    df["Revenue"],
    
    color="orange",
    marker="*"
)
plt.title("Revenue across orders")
plt.xlabel("OrderID")
plt.ylabel("Revenue")
plt.grid(False)
plt.show()


# #Extract total_bill & tip as numpy arrays
# detect missing values in tip and total_bills
# fill missing tip with median 
# rankcustormer by tip percentage
# scatter plot :total bill vs tip
