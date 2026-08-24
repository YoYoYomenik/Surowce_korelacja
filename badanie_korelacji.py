import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plik=pd.read_csv("surowce_otwarcia.csv")
plik["Date"] = pd.to_datetime(plik["Date"])

dane = plik.set_index("Date")

print(dane.head(5).to_string())

plt.figure(figsize = (14,8))
plt.title('Heatmapa korelacji')
sns.heatmap(dane.corr(), annot=True, fmt='.2f')
plt.show()