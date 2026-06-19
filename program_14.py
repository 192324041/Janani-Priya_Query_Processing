import pandas as pd
import numpy as np

df = pd.DataFrame({
    'A':[1,np.nan,3],
    'B':[4,5,np.nan],
    'C':[7,8,9]
})

print("Original DataFrame")
print(df)

df = df.fillna(0)

print("\nAfter Replacing Missing Values")
print(df)
