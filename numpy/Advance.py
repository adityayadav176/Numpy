# np.insert(array, index, value, axis=None)

"""
array - original array
index - 
value - 
axis - 0, row-wise

"""

import numpy as np 

arr = np.array([10,20,30,40,50,60])
print(arr)
new_arr = np.insert(arr, 2, 100)
print(new_arr)

insert_in_2d = np.array([[1,2],[3,4]])
print(insert_in_2d)
new_2d_arr = np.insert(insert_in_2d, 1, [5,6], 0)
print(new_2d_arr)
