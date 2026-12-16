import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('sales.csv')
print(df)

# df["Price_Category"] = df["Price"].apply(
#     lambda x:"Premium" if x > 100,
#     else "Medium" if x > 50
# )

df["Discount"] = df["Price"] * 0.10
df["Disc_Price"]= df["Price"]-df["Discount"]
print(df[[
    "Product",
    "Price",
    "Discount",
    "Disc_Price"
]])

disc_rates={
    "Electronics":0.10,
    "Furniture":0.15,
    "Office Supplies":0.15,
    "Stationary":0.08
}

df["Discount_Rate"] = df["Category"].map(disc_rates)
df["Final_Price"] = (df["Price"]*(1-df["Discount_Rate"]))
df["Revenue"]=(df["Final_Price"]*df["Quantity"])
print(df[[
    "Product",
    "Price",
    "Category",
    "Discount_Rate",
    "Final_Price"
]])


# category_sales = df.groupby("Category")["Revenue"].sum()
# print(category_sales)

category_qty = df.groupby("Category")["Quantity"].sum()
print(category_qty)

category_report = df.groupby("Category").agg(
    Total_ord = ("OrderID","count"),
    Total_qty = ("Quantity","sum"),
    Total_or = ("OrderID","count"),
    Avg_Unit_Price=("Price","mean")
)

print(category_report.round(2))

#Final Summary
print("Total Revenue",df["Final_Price"].sum())
print("Total Quantity",df["Quantity"].sum())
print("Average Qty",df["Quantity"].mean())


group1 = pd.DataFrame({
    "Name":["Swara","Bharat"],
    "Marks":[85,78]
})

group2 = pd.DataFrame({
    "Name":["Charu","Dev"],
    "Marks":[65,95]
})


#combining student groups
combined = pd.concat([group1,group2],ignore_index=True)
print(combined)

students = pd.DataFrame({
    "Rno":[101,102,103],
    "Name":["Ashish","Charu","Dev"]
})

marks = pd.DataFrame({
    "Rno":[101,102,103],
    "Python":[78,65,85],
    "DSA":[87,84,96],
    "ADBMS":[85,86,86],
    "NT":[74,65,70]
})

result = pd.merge(
    students,
    marks,
    on="Rno"
)

#Joins
print(result)

#Left Join
r1 = pd.merge(students,marks,on="Rno",how="left")

#Right Join
r2 = pd.merge(students,marks,on="Rno",how="right")

r3 = pd.merge(students,marks,on="Rno",how="outer")

print(r1)
print(r2)
print(r3)

sensor_data = pd.DataFrame({
    "Date":[
        "2026-12-01 09:00",
        "2026-12-01 10:00",
        "2026-12-01 11:00",
        "2026-12-02 09:00",
        "2026-12-02 10:00"
    ],
    "Temperature":[25,30,31,29,31],
    "Humidity": [65,60,58,63,61]
})

#Using to_datetime method
sensor_data["Date"]= pd.to_datetime(sensor_data["Date"])
print(sensor_data)

#Extract Date Components
sensor_data["Day"] = sensor_data["Date"].dt.day
sensor_data["Hour"] = sensor_data["Date"].dt.hour
sensor_data["Month"] = sensor_data["Date"].dt.month
sensor_data["Year"] = sensor_data["Date"].dt.year
print(sensor_data)

#Daily Average Temperature'
sensor_data["Dateonly"] = sensor_data["Date"].dt.date
daily_avg = sensor_data.groupby(
    'Dateonly',
)["Temperature"].mean()
print(daily_avg)

# Product wise Revenue
df.groupby("Product")["Revenue"].sum().plot(
    kind="bar",
    title="Product Wise Revenue"
)

plt.xlabel("Product")
plt.ylabel("Revenue")
plt.show()


# Temperature Distribution
sensor_data["Temperature"].plot(
    kind="hist",
    title="Temperature Distribution"
)

plt.xlabel("Temperature")
plt.show()


# Temperature Variation
sensor_data["Temperature"].plot(
    kind="line",
    marker="o",
    title="Temperature Variation"
)

plt.xlabel("Date")
plt.ylabel("Temperature")
plt.show()