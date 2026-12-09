import numpy as np

print("Numpy Arrays and Dimensions")
print("\n")
a=np.array(10)
b=np.array([1,2,3])
c=np.array([[1,2,3],[4,5,6]])
d=np.array([[[1,2],[3,4]],[[5,6],[7,8]]])

print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)
print("\n")

print("Array attributes")
print("\n")
arr=np.array([[10,20,30],
              [40,50,60]])
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)
print(arr.itemsize) #bytes per element

#creation methods
print("Array creation methods")
print("\n")
print(np.zeros((2,3)))
print(np.ones((2,3)))
print(np.full((2,3),7))
print(np.eye(3))
print(np.arange(1,10,2))
print(np.linspace(0,10,5)) # number of evenly spaced samples, calculated over the interval [start, stop]

print("Array indexing and slicing")
print("\n")

arr = np.array([10, 20, 30, 40, 50])

print(arr[0])
print(arr[-1])
print(arr[1:4])
print(arr[:3])
print(arr[::2])
print(arr[::-1]) #reversing the array

print("2D Array indexing and slicing")
print("\n")
arr = np.array([[10, 20, 30],
                [40, 50, 60],
                [70, 80, 90]])

print(arr[1, 2])
print(arr[0, :])
print(arr[:, 1])
print(arr[0:2, 1:3])
print(arr[::2, ::2]) #slicing with step
print("\n")

print("Reshaping and Transposing Arrays")
print("\n")
arr = np.arange(1, 7)

matrix = arr.reshape(2, 3)

print(matrix)
print(matrix.T)
print(matrix.flatten())

print("Vectorization and broadcasting")
print("\n")

arr = np.array([1, 2, 3, 4])

print(arr * 2)
print(arr ** 2)
print(arr + 10)

a = np.array([[1, 2, 3],
              [4, 5, 6]])

b = np.array([10, 20, 30])

print(a + b)

print("Statistical operations")
print("\n")
marks = np.array([75, 80, 65, 90, 85])

print(np.sum(marks))
print(np.mean(marks))
print(np.median(marks))
print(np.min(marks))
print(np.max(marks))
print(np.std(marks))
print(np.var(marks))
print(np.argmax(marks))
print(np.argmin(marks))

print("Understanding axis")
print("\n")
arr = np.array([[10, 20, 30],
                [40, 50, 60]])

print(np.sum(arr, axis=0))
print(np.sum(arr, axis=1))

print("Boolean indexing and filtering")
print("\n")
marks = np.array([45, 78, 90, 32, 67, 85])

print(marks > 60)

print(marks[marks > 60])

print(marks[(marks > 60) & (marks < 85)])

print(np.where(marks >= 40, "Pass", "Fail"))

print("Matrix Multiplication")
print("\n")
a = np.array([[1, 2],
              [3, 4]])

b = np.array([[5, 6],
              [7, 8]])

print(a * b)
print(a @ b)