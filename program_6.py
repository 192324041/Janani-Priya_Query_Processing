import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Alphabet_Stock.csv")

df["Date"] = pd.to_datetime(df["Date"])

data = df[(df["Date"] >= "2020-01-01") &
          (df["Date"] <= "2020-12-31")]

plt.figure(figsize=(10,5))
plt.scatter(data["Volume"], data["Close"])

plt.title("Trading Volume vs Stock Price")
plt.xlabel("Volume")
plt.ylabel("Closing Price")
plt.show()
