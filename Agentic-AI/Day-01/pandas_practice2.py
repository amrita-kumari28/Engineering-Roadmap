import numpy as np
import pandas as pd

dirty_df = pd.DataFrame({
    "Name": ["Aditi", "Rahul", "Shruti", "Krish", "Amrita"],
    "Java": [85, np.nan, 90, 56, 82],
    "Python": [78, 88, np.nan, 62, 76],
    "SQL": [92, 74, 89, np.nan, 85]
})

print(dirty_df)
print("\n")
print("Detecting missing values")
print(dirty_df.isna())
print("\n")
print("Counting missing values")
print(dirty_df.isna().sum())
print("\n")

print("Removing missing values")
print(dirty_df.dropna())
print("\n")
print("Filling missing values")
print(dirty_df.fillna(0))
print("\n")
cleaned=dirty_df.copy()
cleaned["Java"]=cleaned["Java"].fillna(cleaned["Java"].mean())
cleaned["Python"]=cleaned["Python"].fillna(cleaned["Python"].median())
cleaned["SQL"]=cleaned["SQL"].fillna(cleaned["SQL"].mode()[0])
print(cleaned)

print("\n")
print("Adding,updating and deleting columns")
df["Total"] = df["Java"] + df["Python"] + df["SQL"]

df["Average"] = df["Total"] / 3

print(df)
print("\n")

df["Result"] = np.where(
    df["Average"] >= 75,
    "Pass",
    "Fail"
)
print(df)

print("\n")
print("updating")
df.loc[0,"Java"] = 95
print(df)

print("\n")
print("Deleting")
df.drop(columns=["Result"])
print(df)

print("\n")
print("Renaming columns")
df = df.rename(columns={"Java": "Java_Marks"})
print(df)

print("\n")
print("Duplicates")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("sorting")
print(df.sort_values("Java"))
print(df.sort_values("Java", ascending=False))
print(df.sort_values(
    ["Department", "Java"],
    ascending=[True, False]
))
print(df.nlargest(3, "Java"))

print("\n")
print("Grouping and aggregation")
print(df.groupby("Department")["Java"].mean())
print(df.groupby("Department")["Java"].agg(
    ["mean", "min", "max", "count"]
))
print(df.groupby("Department")[
    ["Java", "Python", "SQL"]
].mean())

print("\n")
print("Counting values")
print(df["Department"].value_counts())