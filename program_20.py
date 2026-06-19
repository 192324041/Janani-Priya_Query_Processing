import pandas as pd

df = pd.DataFrame({
    'Name':['Apple','Banana','Orange','Mango']
})

substring = "an"

result = df[df['Name'].str.contains(substring, case=False)]

print(result.index)
