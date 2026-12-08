#Write a program for Linear separation. 
 
import matplotlib.pyplot as plt 
import numpy as np 
print(" ") 
  
fig, ax = plt.subplots() 
xmin, xmax = -0.2, 1.4 
X = np.arange(xmin, xmax, 0.1) 
ax.scatter(0, 0, color="r") 
ax.scatter(0, 1, color="g") 
ax.scatter(1, 0, color="g") 
ax.scatter(1, 1, color="g") 
ax.set_xlim([xmin, xmax]) 
ax.set_ylim([-0.1, 1.1]) 
m = -1 
ax.plot(X, m * X + 0.6, label="decision boundary") 
plt.title(" ") 
plt.show() 
#plt.plot()
