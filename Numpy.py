"""
===========================================================
NumPy Basics
===========================================================

NumPy (Numerical Python) is a library used for:
1. Fast mathematical computations
2. Working with multi-dimensional arrays
3. Scientific computing
4. Machine Learning and Deep Learning

Installation:
pip install numpy
"""

# Import NumPy
import numpy as np


# ===========================================================
# 1. Creating Arrays
# ===========================================================

# 1D Array
arr1 = np.array([10, 20, 30, 40, 50])
print("1D Array:", arr1)

# 2D Array (Matrix)
arr2 = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print("\n2D Array:")
print(arr2)

# 3D Array
arr3 = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print("\n3D Array:")
print(arr3)


# ===========================================================
# 2. Checking Array Properties
# ===========================================================

print("\nShape:", arr2.shape)      # Rows and Columns
print("Dimensions:", arr2.ndim)   # Number of dimensions
print("Size:", arr2.size)         # Total elements
print("Datatype:", arr2.dtype)


# ===========================================================
# 3. Creating Special Arrays
# ===========================================================

# Array of zeros
zeros = np.zeros((2, 3))
print("\nZeros Array:")
print(zeros)

# Array of ones
ones = np.ones((3, 2))
print("\nOnes Array:")
print(ones)

# Identity Matrix
identity = np.eye(4)
print("\nIdentity Matrix:")
print(identity)

# Array with consecutive numbers
arr = np.arange(1, 11)
print("\nUsing arange():")
print(arr)

# Evenly spaced numbers
lin = np.linspace(0, 1, 5)
print("\nUsing linspace():")
print(lin)


# ===========================================================
# 4. Indexing
# ===========================================================

numbers = np.array([10, 20, 30, 40, 50])

print("\nFirst Element:", numbers[0])
print("Last Element:", numbers[-1])

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("\nMatrix:")
print(matrix)

print("Element at row 2 column 3:", matrix[1][2])
print("Element:", matrix[2, 1])


# ===========================================================
# 5. Slicing
# ===========================================================

print("\nArray:", numbers)

print("First 3 elements:", numbers[:3])
print("Last 2 elements:", numbers[-2:])
print("Middle elements:", numbers[1:4])

print("\nMatrix Slicing")
print(matrix)

print("First Row:", matrix[0])
print("Second Column:", matrix[:, 1])
print("First Two Rows:")
print(matrix[:2])

print("First Two Columns:")
print(matrix[:, :2])


# ===========================================================
# 6. Reshaping Arrays
# ===========================================================

arr = np.arange(1, 13)

print("\nOriginal Array:")
print(arr)

reshaped = arr.reshape(3, 4)

print("\nReshaped into 3x4:")
print(reshaped)


# ===========================================================
# 7. Mathematical Operations
# ===========================================================

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("\nAddition:")
print(a + b)

print("\nSubtraction:")
print(a - b)

print("\nMultiplication:")
print(a * b)

print("\nDivision:")
print(a / b)

print("\nPower:")
print(a ** 2)

print("\nSquare Root:")
print(np.sqrt(a))


# ===========================================================
# 8. Aggregate Functions
# ===========================================================

arr = np.array([10, 20, 30, 40, 50])

print("\nSum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Standard Deviation:", np.std(arr))
print("Variance:", np.var(arr))


# ===========================================================
# 9. Matrix Operations
# ===========================================================

A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

print("\nMatrix A")
print(A)

print("\nMatrix B")
print(B)

print("\nMatrix Addition")
print(A + B)

print("\nMatrix Subtraction")
print(A - B)

# Matrix Multiplication
print("\nMatrix Multiplication")
print(np.matmul(A, B))

# Another way
print("\nUsing @ operator")
print(A @ B)

# Transpose
print("\nTranspose")
print(A.T)


# ===========================================================
# 10. Boolean Indexing
# ===========================================================

arr = np.array([5, 10, 15, 20, 25])

print("\nOriginal:")
print(arr)

print("Elements greater than 10")
print(arr[arr > 10])

print("Even Elements")
print(arr[arr % 2 == 0])


# ===========================================================
# 11. Copy vs View
# ===========================================================

original = np.array([1, 2, 3])

# View shares memory
view = original.view()

# Copy creates new memory
copy = original.copy()

original[0] = 100

print("\nOriginal:", original)
print("View:", view)
print("Copy:", copy)


# ===========================================================
# 12. Random Arrays
# ===========================================================

print("\nRandom Integers")
print(np.random.randint(1,100,size=(3, 3)))

print("\nRandom Decimal Numbers")
print(np.random.rand(3, 3))


# ===========================================================
# 13. Array-based Calculations
# ===========================================================

marks = np.array([80, 70, 90, 95, 88])

print("\nStudent Marks")
print(marks)

print("Average:", np.mean(marks))
print("Highest:", np.max(marks))
print("Lowest:", np.min(marks))

# Add grace marks to every student
grace_marks = marks + 5

print("\nAfter Grace Marks")
print(grace_marks)


# ===========================================================
# 14. Broadcasting
# ===========================================================

arr = np.array([1, 2, 3])

# NumPy automatically applies the scalar to every element
print("\nBroadcasting")
print(arr + 10)

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

# Add 100 to every element
print(matrix + 100)


# ===========================================================
# 15. Useful Functions
# ===========================================================

arr = np.array([30, 10, 20, 40])

print("\nSorted")
print(np.sort(arr))

print("\nUnique Values")
print(np.unique([1, 2, 2, 3, 4, 4, 5]))

print("\nConcatenate Arrays")
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(np.concatenate((a, b)))

print("\nMaximum Index")
print(np.argmax(arr))

print("Minimum Index")
print(np.argmin(arr))


# ===========================================================
# 16. Mini Practice Problems
# ===========================================================

print("\n========== Practice ==========")

numbers = np.arange(1, 11)

print("Numbers:", numbers)

print("Square:")
print(numbers ** 2)

print("Cube:")
print(numbers ** 3)

print("Sum:")
print(np.sum(numbers))

print("Mean:")
print(np.mean(numbers))

print("Numbers Greater than 5:")
print(numbers[numbers > 5])

matrix = np.arange(1, 10).reshape(3, 3)

print("\nMatrix")
print(matrix)

print("Diagonal")
print(np.diag(matrix))

print("Transpose")
print(matrix.T)

print("Matrix * Matrix")
print(matrix @ matrix)

print("\n========== End ==========")