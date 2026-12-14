import pandas as pd 

data = {
    "Name": ['Ram', "Shyam", "Ghanshyam", "Dhanshyam", "Aditi", "Jagdish", "Raj", "Simran"],
    "Age":[20, 30, 50, 30, 35, 25, 30, 32],
    "Salary": [50000, 63000, 70000, 48000, 90000, 50000, 30000, 28000],
    "Performance Score":[90, 80, 70, 80, 85, 97, 79, 90],
}

df = pd.DataFrame(data)
print(df)
print("Names (Single column returbn series)")
name = df['Name']
print(name)

# seleceting multiple column

subset = df[["Name", "Salary"]]
print("Subset with name and salary")

print(subset)