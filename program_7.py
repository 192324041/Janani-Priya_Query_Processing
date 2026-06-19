import pandas as pd

df = pd.read_csv("sales_data.csv")

table = pd.pivot_table(df,
                       values="Sale_amt",
                       index="Item",
                       aggfunc=["max","min"])

print(table)
