import matplotlib.pyplot as plt
import numpy as np


#we use numpy because it is faster than normal array
x = np.array([2023,2024,2025,2026])
y = np.array([15,25,30,20])

plt.plot(x,y)
plt.show()