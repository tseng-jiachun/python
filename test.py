import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sensor_data.csv")
hot = df[df['value'] > 800]

plt.plot(df['index'], df['value'], marker='o')
plt.title('Readings')
plt.xlabel('Index')
plt.ylabel('Value')

plt.scatter(hot['index'], hot['value'], color='red',zorder=3)
plt.axhline(y=800, color='orange', linestyle='--')
plt.savefig("report.png")
print(f"共{len(df)}筆,平均{df['value'].mean():.1f}")
print(f"最高: {df['value'].idxmax()}  {df['value'].max()}")
print(f"最低: {df['value'].idxmin()}  {df['value'].min()}")
print(f"超過800: {len(hot)}筆")
plt.show()