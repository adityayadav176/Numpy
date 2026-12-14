import pandas as pd 
df = pd.read_json(r"C:\Users\hyd\Desktop\numpy\output.json")

print('Display starting 5 rows')
print(df.head())

print('Display 10 rows from last')
print(df.tail())

print('Displaying the info of data set')
print(df.info())