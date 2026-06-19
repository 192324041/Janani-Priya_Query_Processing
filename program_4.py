import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Alphabet_Stock.csv")

df["Date"] = pd.to_datetime(df["Date"])

data = df[(df["Date"] >= "2020-01-01") & (df["Date"] <= "2020-12-31")]

plt.figure(figsize=(10,5))
plt.plot(data["Date"], data["Close"])
plt.title("Alphabet Inc. Stock Price")
plt.xlabel("Date")
plt.ylabel("Closing Price")
plt.xticks(rotation=45)
plt.show()
