import pandas as pd 

# read data from csv file into dataframe
df = pd.read_csv(r"C:\Users\hyd\Desktop\numpy\i.csv")
df = pd.read_excel(r"C:\Users\hyd\Desktop\numpy\sample_students.xlsx")
df = pd.read_json(r"C:\Users\hyd\Desktop\numpy\sample_students.json")
print(df)