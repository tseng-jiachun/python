import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("log.csv")
print("共", len(df), "筆")
print("平均:", df["Value"].mean())
print("最大值:", df["Value"].max())

plt.plot(df["Value"])
plt.title("Value over Time")
plt.xlabel("reading #")
plt.ylabel("Value")  
plt.show()