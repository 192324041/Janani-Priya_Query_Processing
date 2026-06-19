import pandas as pd

df = pd.DataFrame({
    'School_Code':['S1','S1','S2','S2','S3'],
    'Class':['10','9','10','9','10'],
    'Name':['Ram','Sam','John','Riya','Kavi'],
    'Age':[15,16,15,14,16]
})

group = df.groupby(['School_Code','Class'])

for name, data in group:
    print(name)
    print(data)
