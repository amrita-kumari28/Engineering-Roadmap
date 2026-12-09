import pandas as pd

print("Pandas Series")
marks = pd.Series([85, 90, 78, 92])

print(marks)
print("\n")

marks = pd.Series(
    [85, 90, 78, 92],
    index=["Java", "Python", "SQL", "ML"]
)

print(marks)
print(marks["Python"])

print("\n")

print("Pandas DataFrame")
data = {
    "Name": ["Aditi", "Rahul", "Shruti", "Krish", "Amrita"],
    "Java": [85, 67, 90, 56, 82],
    "Python": [78, 88, 95, 62, 76],
    "SQL": [92, 74, 89, 70, 85],
    "Department": ["CSE", "IT", "CSE", "IT", "CSE"]
}

df = pd.DataFrame(data)

print(df)

df.to_csv("data.csv", index=False)
new_df=pd.read_csv("data.csv")
print(new_df)

print("\n")
print("Data exploration")

print(df.head()) #first 5 row
print(df.tail()) #last 5 rows
print(df.shape) # no. of rows & col
print(df.columns) # column names
print(df.dtypes) # data types of each column
print(df.describe()) # statistical summary

df.info() # information about the DataFrame

print("\n")
print("Indexing")
print(df["Java"]) #series 
print(df[["Name","Java"]]) #DataFrame
print("\n")
# Select row with index label 0
print(df.loc[0])
print("\n")
# Select first row by position
print(df.iloc[0])
print("\n")
# Select Java marks of row 2
print(df.loc[2, "Java"])
print("\n")
# Same value using integer positions
print(df.iloc[2, 1])

print("\n")
print("Filtering")

print(df[df["Java"] > 80]) # filter rows where Java marks are greater than 80
print(df[
    (df["Java"] > 80) &
    (df["Python"] > 75)
])
print(df[df["Department"] == "CSE"])
print(df[df["Name"].isin(["Aditi", "Amrita"])])
print(df[df["Name"].str.startswith("A")])