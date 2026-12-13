import numpy as np 
arr_1d = np.array([1,2,3,4,5])
arr_2d = np.array([[1,2,3],[4,5,6],[7,8,9]])
arr_mul = np.array([1,2,3,4])
# print(arr_2d)

# np.array([element])
import numpy as np 
arr = np.array([1,2,3,4])
# print(arr)

# Default values in array
zerosArray = np.zeros(3)
print(zerosArray)

# ones array
ones_array = np.ones((2, 3))
print(ones_array)

# Special filled array

filled_array = np.full((2, 2), 7)
print(filled_array)

# Creating sequence of numbers in numpy
# arance(start, stop, step)

sequence_array = np.arange(1, 10, 1)
print(sequence_array)

# creating identity matrices
# eye(size)

identity_mat = np.eye(3)
print(identity_mat)

