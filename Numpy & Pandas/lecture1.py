import numpy as np
marks = np.array([
    [78,82,72,86],
    [38,70,72,75],
    [88,92,85,74],
    [35,55,42,63],
])

print(marks)

import pandas as pd
data = {
    "Name":["Neha","Rohit","Swara","Reva"],
    "Python":[78, 82, 72, 86],
    "DSA":[38, 70, 72, 75],
    "ADBMS":[88, 92, 85, 74],
    "NT": [35, 55, 42, 63],
}
df = pd.DataFrame(data)
print(df)
print(df.shape)
print(df.columns)
print(df.index)
print(df.size)
print(df.dtypes)
print(df[["Name","Python"]])
print(df.loc[[0,3]])
print(df.loc[0:3])
print(df.loc[0,"Python"])

#Basic Operations on DataFrame
#Calculate Total Marks
df["Total"] = df["Python"] + df["DSA"] + df["ADBMS"] + df["NT"]
print(df)

#Calculate Average Marks
df["Average"] = df[["Python","DSA","ADBMS","NT"]].mean(axis=1)
print(df)

#Rename Column
df.rename(columns={"NT":"Net Tech"},inplace=True)
print(df)

#Delete Column
df.drop(columns={"Average"},inplace=True)
print(df)