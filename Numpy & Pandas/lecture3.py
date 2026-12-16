import pandas as pd
df = pd.read_csv('sales.csv')
print(df)

#display first five records
print("-----------First Five Records--------------")
print(df.head())

#display last five records
print("-----------Last Five Records--------------")
print(df.tail())

#Check Number of rows and columns
print("----------------Rows and Cols-------------")
print(df.shape)

#Understand cols database and not null types
print("----------------Columns Info--------------")
print(df.info())

#Statistical summary about dataframe 
print("----------------Summary--------------")
print(df.describe())

#Unique Category 
print("----------------Unique Category--------------")
print(df["Category"].unique())

#Unique Category Count
print("----------------Unique Category Count--------------")
print(df["Category"].value_counts())

#Filtering Products based on price
print("----------------Price Greater than 1000------------")
exp_products = df[(df["Price"]>100)]
print(exp_products)

#Filtering data based on multiple conditions
print("----------------Multiple Conditions Filter------------")
result = df[
    (df["Category"]=="Electronics") & (df["Price"]>100)
]
print(result)

#Sort the producst by price
print("----------------Sorted By Price in Descending------------")
sorted_df = df.sort_values(
    by="Price",
    ascending=False
)
print(sorted_df)

#Sorting based on multiple conditions
print("----------------Multiple Conditions Sorting------------")
sort_df = df.sort_values(
    by = ["Category","Price"],
    ascending=[True,False]
)
print(sort_df)

#Handling missing Values and duplicate data
data = {
    "Name":["Rohan","Harshita","Chitra","Rohan","Ameya","Chitra"],
    "Marks":[85,75,74,85,91,74],
    "Attendance":[72,56,None,85,72,None]
}
df2 = pd.DataFrame(data)
print(df2)

#display missing values
print("-------------Missing Values-----------")
print(df2.isnull())

#display total count missing values
print("-------------Total Missing Values-----------")
print((df2.isnull()).sum())

#Remove records containing missing values
print("-------------Remove Records Values-----------")
clean_df2 = df.dropna()
print((clean_df2))

#Fill missing values
print("-------------Fill Missing Values-----------")
df2["Marks"] = df2["Marks"].fillna(df2["Marks"].mean())
df2["Attendance"] = df2["Attendance"].fillna(df2["Attendance"].mean())
print((df2))

#display duplicate records
print("-------------Duplicate Values-----------")
print(df2.duplicated())


#Remove Duplicated records
print("-------------Duplicate Values-----------")
df2 = df2.drop_duplicates(subset="Name")
print(df2)