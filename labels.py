import matplotlib.pyplot as plt
import numpy as np


#we use numpy because it is faster than normal array
x = np.array([2023,2024,2025,2026])
y1 = np.array([15,25,30,20])
y2 = np.array([17,26,40,10])
y3 = np.array([22,23,30,10])

plt.title("class size",fontsize=25,family="Times New Roman",
          fontweight="bold",color="red" )

plt.xlabel("Year", fontsize=20, family= "Arial",fontweight="bold",color="red")
plt.ylabel("Students",fontsize=20,family= "Arial",fontweight="bold",color="red")



plt.plot(x,y1)
plt.plot(x,y2)
plt.plot(x,y3)

plt.show()