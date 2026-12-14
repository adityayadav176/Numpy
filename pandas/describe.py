import pandas as pd 

data = {
    "Name": ['Ram', "Shyam", "Ghanshyam", "Dhanshyam", "Aditi", "Jagdish", "Raj", "Simran"],
    "Age":[20, 30, 50, 30, 35, 25, 30, 32],
    "Salary": [50000, 63000, 70000, 48000, 90000, 50000, 30000, 28000],
    "Performance Score":[90, 80, 70, 80, 85, 97, 79, 90],
}

# df = pd.DataFrame(data)
# print("Sample DataFrame")
# print(df)
# print('Descriptive Statistics')
# print(df.describe())

df = pd.DataFrame(data)
print(df)
print(f'Shape: {df.shape}')
print(f'Column Names : {df.columns}')



