import numpy as np 

arr = np.array([10,20,30,40,50,60])

print(arr[0])
print(arr[1])
print(arr[-1])

# slicing
# arr[start, end] , start to end -1

print(arr[1:5])
print(arr[:5])
print(arr[::2])
print(arr[::-1])

# fancy indexing

print(arr[[0,2,4]])

# boolean masking

print(arr[arr > 25])

# reshaping the array
# reshape(rows, columbs)

reshaped_arr = arr.reshape(2,3)
print(reshaped_arr)

# ravel, flatten

arr_2d = np.array([[1,2,3],[4,5,6]])

print(arr.ravel())
print(arr.flatten())

print(arr_2d)
