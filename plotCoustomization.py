import matplotlib.pyplot as plt
import numpy as np


#we use numpy because it is faster than normal array
x = np.array([2023,2024,2025,2026])
y1 = np.array([15,25,30,20])
y2 = np.array([17,26,40,10])
y3 = np.array([22,23,30,10])

line_style = dict(marker=".",
         markersize=30,
         markerfacecolor="red",
         markeredgecolor="black",
         linestyle="dashed",
         linewidth=2,color="yellow")

plt.plot(x,y1,marker=".",
         markersize=30,
         markerfacecolor="red",
         markeredgecolor="black",
         linestyle="dashed",
         linewidth=2,color="green" )

plt.plot(x,y2,marker=".",  markersize=30,
         markerfacecolor="red",
         markeredgecolor="black",
         linestyle="dashed",
         linewidth=2,color="blue")

plt.plot(x,y3,**line_style)

plt.show()