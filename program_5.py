import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Alphabet_Stock.csv")

df["Date"] = pd.to_datetime(df["Date"])

data = df[(df["Date"] >= "2020-01-01") & (df["Date"] <= "2020-01-31")]

plt.figure(figsize=(10,5))
plt.bar(data["Date"], data["Volume"])
plt.title("Alphabet Inc. Trading Volume")
plt.xlabel("Date")
plt.ylabel("Volume")
plt.xticks(rotation=45)
plt.show()
