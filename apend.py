import numpy as np 

arr = np.array([10,20,30,40,50,60])

# Apeend in array
new_arr = np.append(arr, 70)
print(new_arr)

arr1 = np.array([1,2])
arr2 = np.array([3,4])

# Concatenate
arr3 = np.concatenate((arr1, arr2))
print(arr3)

# remove
"""
np.delete() returns new array
flatten array
"""

del_arr = np.delete(arr3, 3)
print(del_arr)

arr_2d = np.array([[1,2,3], [4,5,6]])

# Delete in 2d
new_del_2d = np.delete(arr_2d, 0, axis=0)
print(new_del_2d)



