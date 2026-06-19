import pandas as pd
import numpy as np

df = pd.DataFrame({
    'A':[1,np.nan,np.nan],
    'B':[np.nan,5,np.nan],
    'C':[7,np.nan,9],
    'D':[np.nan,8,np.nan]
})

print(df)

result = df[df.isnull().sum(axis=1) >= 2]

print("\nRows with at least 2 NaN values")
print(result)
