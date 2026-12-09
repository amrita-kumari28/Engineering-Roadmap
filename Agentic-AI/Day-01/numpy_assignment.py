import numpy as np

marks = np.array([
    [85, 78, 92],
    [67, 88, 74],
    [90, 95, 89],
    [56, 62, 70],
    [82, 76, 85]
])

# Q1
print("Shape:", marks.shape)
print("Dimensions:", marks.ndim)
print("Size:", marks.size)

# Q2
print("Student averages:", np.mean(marks, axis=1))

# Q3
print("Subject averages:", np.mean(marks, axis=0))

# Q4
print("Highest marks:", np.max(marks))
print("Lowest marks:", np.min(marks))

# Q5
total = np.sum(marks, axis=1)
print("Top student:", np.argmax(total) + 1)

# Q6
print("Python marks:", marks[:, 1])

# Q7
print("Marks above 80:", marks[marks > 80])

# Q8
print("Bonus marks:", marks + 5)

# Q9
print("Transpose:", marks.T)

# Q10
print("Subject standard deviation:",
      np.std(marks, axis=0))