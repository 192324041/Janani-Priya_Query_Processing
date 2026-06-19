import pandas as pd

df = pd.DataFrame({
    'School_Code':['S1','S1','S2','S2','S3'],
    'Name':['Ram','Sam','John','Riya','Kavi'],
    'Age':[15,16,15,14,16]
})

result = df.groupby('School_Code')['Age'].agg(['mean','min','max'])

print(result)
