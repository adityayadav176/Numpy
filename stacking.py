"""
vertically
horizontally

vstack() row wise
hstack() columns
"""

import numpy as np 

arr1 = np.array([10,20,30])
arr2 = np.array([40,50,60])

print(np.stack((arr1, arr2)))
print(np.hstack((arr1, arr2)))



