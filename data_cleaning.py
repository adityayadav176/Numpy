# importing necessart libraries

import pandas as pd
import numpy as np 

print(pd.__version__)
print(np.__version__)

# load dataset
df = pd.read_csv(r"C:\Users\hyd\Downloads\indian_employee_data_50.csv")
print(df.head())

# checking the missing values

print('Missiing values in each colums')
print(df.isnull().sum())

# fill nan to something



