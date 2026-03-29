import matplotlib.pyplot as plt
import numpy as np

#scatter graph = shows the relationship between two variable
#                Helps to identify a correlation (+,-, None)
#                Example: Study hours vs. Test scores

x1 = np.array([0,1,1,2,3,4,5,6,7,7,8]) #hours study
y1 = np.array([55,60,65,62,68,70,75,78,82,85,87]) #Grades

x2 = np.array([0,1,2,2,3,4,5])
y2= np.array([55,50,65,62,78,70,48])

plt.scatter(x1,y1, color = "Skyblue", alpha=0.5,
            s = 200, label = "class A")

plt.scatter(x2,y2, color = "red", alpha=0.5,
            s = 200, label = "class B")

plt.title("Test Scores")
plt.xlabel("Hours Studied")
plt.ylabel("Grades")

#kone me upar class a aur class B dikhane ke liye
plt.legend()

plt.show()