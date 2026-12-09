import pandas as pd
import numpy as np

data = {
    "Employee": [
        "Aarav", "Diya", "Rohan", "Meera",
        "Ishaan", "Ananya", "Kabir", "Siya"
    ],
    "Department": [
        "IT", "HR", "IT", "Finance",
        "HR", "Finance", "IT", "HR"
    ],
    "Salary": [
        50000, 42000, 60000, 55000,
        np.nan, 65000, 48000, 45000
    ],
    "Experience": [2, 1, 4, 3, 2, 5, 1, 3],
    "Performance": [85, 78, 92, 88, 75, 95, 80, 82]
}

df = pd.DataFrame(data)

# Q1: Dataset exploration
print(df.head(3))
print(df.shape)
print(df.columns)

# Q2: Statistical summary
print(df.describe())

# Q3: Missing values
print(df.isna().sum())

# Q4: Handle missing salary
df["Salary"] = df["Salary"].fillna(
    df["Salary"].mean()
)

# Q5: Select columns
print(df[["Employee", "Salary"]])

# Q6: Salary filtering
print(df[df["Salary"] > 50000])

# Q7: Multiple conditions
print(df[
    (df["Department"] == "IT") &
    (df["Performance"] > 80)
])

# Q8: Annual salary
df["Annual_Salary"] = df["Salary"] * 12

# Q9: Rating
df["Rating"] = np.where(
    df["Performance"] >= 85,
    "High",
    "Normal"
)

# Q10: Sorting
print(df.sort_values("Salary", ascending=False))

# Q11: Department-wise average salary
print(df.groupby("Department")["Salary"].mean())

# Q12: Top 3 performers
print(df.nlargest(3, "Performance"))

# Q13: Employee count
print(df["Department"].value_counts())

# Q14: Export cleaned dataset
df.to_csv("employees_cleaned.csv", index=False)

print(df)