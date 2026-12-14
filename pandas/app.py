import pandas as pd 

# read data from csv file into dataframe
# # df = pd.read_csv(r"C:\Users\hyd\Desktop\numpy\i.csv")
# # df = pd.read_excel(r"C:\Users\hyd\Desktop\numpy\sample_students.xlsx")
# # df = pd.read_json(r"C:\Users\hyd\Desktop\numpy\sample_students.json")
# print(df)

# if data in cloud than gcsfs libary to read data

data = {
    "Name": ['Aditya', 'Rahul', 'Ansh'],
    "Age": [19,20,20],
    "City":['Agra', 'Mathura', 'Delhi']
}

df = pd.DataFrame(data)
print(df)

df.to_csv("output.csv", index=False)
df.to_json("output.json", index=False)
df.to_excel("output.xlsx")