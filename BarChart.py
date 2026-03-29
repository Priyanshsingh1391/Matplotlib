import matplotlib.pyplot as plt
import numpy as np

#bar chart = compare categories of data by representing each category with a bar

categories = ["Grain","Fruits","Vegetables","Proteins","Dairy","Sweets"]
values = np.array([1,2,3,4,5,6])

plt.bar(categories,values, color= "skyblue")
#for horizontal bar chart
#plt.barh(categories,values,color= "red")

plt.title("Daily Consumption")
plt.xlabel("Food")
plt.ylabel("Quantity")

plt.show()