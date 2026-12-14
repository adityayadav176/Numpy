import pandas as pd 

data = {
    "Name": ['Ram', "Shyam", "Ghanshyam", "Dhanshyam", "Aditi", "Jagdish", "Raj", "Simran"],
    "Age":[20, 30, 50, 30, 35, 25, 30, 32],
    "Salary": [50000, 63000, 70000, 48000, 90000, 50000, 30000, 28000],
    "Performance Score":[90, 80, 70, 80, 85, 97, 79, 90],
}

df = pd.DataFrame(data)

high_salary = df[df['Salary'] > 50000]
print(high_salary)

# filtering rows salary > 50k & age > 30

filtered = df[(df['Age'] > 30) & (df['Salary'] > 50000)]
print("Employee list is : ", filtered)

using OR condition

filtered_OR = df[(df['Age'] > 35) | (df['Performance Score'] > 90)]
print(filtered_OR)