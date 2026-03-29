import matplotlib.pyplot as plt
import numpy as np

from BarChart import values

categories = ["Freshmen","Sophomores","Juniors","Seniors"]
values = np.array([300,250,275,225])
colors = ["red","green","blue","yellow"]

plt.pie(values, labels=categories, autopct="%1.1f%%",colors=colors
        ,explode=[0,0,0,0.1])

plt.title("Priyansh")

plt.show()