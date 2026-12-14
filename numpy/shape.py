import numpy as np 
arr_2d = np.array([[1,2,3], [4,5,6]])

# Shapes Dimentions
shape = np.shape(arr_2d)
print(shape)

# size
size = np.size(arr_2d)
print(size)

# ndim() || dimetions

arr_1d = np.array([1,2,3])
arr_2d = np.array([[1,2,3], [4,5,6]])
arr_3d = np.array([[1,2], [3,4], [5,6], [7,8]])

print(arr_1d.ndim)
print(arr_2d.ndim)
print(arr_3d.ndim)

# dtype - type of a array

print(arr_1d.dtype)

# array = type convert

float_array = np.array([1.2, 3.4, 2.3])
string_array = np.array(["123", "121"])
int_arr1 = string_array.astype(int)
int_arr = float_array.astype(int)
print(int_arr)
print(int_arr1)

new_arr = np.array([1,2,3,4])

print(new_arr * 2)
print(new_arr + 2)
print(new_arr ** 2)

# Aggregations

# min max sum 

print(np.sum(new_arr))
print(np.mean(new_arr))
print(np.min(new_arr))
print(np.max(new_arr))
print(np.std(new_arr))
print(np.var(new_arr))
