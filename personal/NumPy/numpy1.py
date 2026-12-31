import numpy as np

#1D array - A single line of elements
arr = np.array([1, 2, 3, 4, 5, 6])
print("Array:", arr)

#2D array - A matrix of elements (Rows and Columns)
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
print("2D Array:\n", arr2d)

#Array properties - MetaData about the array
#Shape - The dimensions of the array
print("Shape of arr:", arr.shape)
print("Shape of arr2d:", arr2d.shape)
#Number of dimensions - The number of axes (dimensions) of the array
print("Number of dimensions of arr:", arr.ndim)
print("Number of dimensions of arr2d:", arr2d.ndim)
#Data type - The type of elements in the array
print("Data type of arr:", arr.dtype)
print("Data type of arr2d:", arr2d.dtype)
#Size - The total number of elements in the array
print("Size of arr:", arr.size)
print("Size of arr2d:", arr2d.size)

#Basic operations with arrays
#Vectorized operations - Performing operations on entire arrays without explicit loops
array = np.array([1, 2, 3, 4, 5])
print(array + 5)
print(array * 2)
#Reshaping - Changing the shape of an array without changing its data
main = np.array([[1, 2, 3], [4, 5, 6]])
reshaped = main.reshape(3, 2)
print("Reshaped Array:\n", reshaped)
