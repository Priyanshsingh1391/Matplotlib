import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv('data.csv')

type_count = df["Type1"].value_counts(ascending=True)

plt.barh(type_count.index, type_count.values, color = "pink",edgecolor="black")

plt.title('# of pokemon by Primary type')
plt.xlabel('count')
plt.ylabel('Type')

plt.tight_layout()


plt.show()