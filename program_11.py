import pandas as pd
import numpy as np

df = pd.DataFrame(np.random.randint(1,100,size=(10,4)),
                  columns=['A','B','C','D'])

df.iloc[2,1] = np.nan
df.iloc[5,3] = np.nan

print(df)

df.style.highlight_null(color='yellow')
