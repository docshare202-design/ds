#Write a program for Radial Basis function. 

import numpy as np 
print(" ") 
  
# Input data 
X = np.array([1, 2, 3, 4, 5]) 
  
# Target output 
Y = np.array([2, 4, 6, 8, 10]) 
  
# Define RBF function 
def rbf(x, center, sigma): 
    return np.exp(-((x - center) ** 2) / (2 * sigma ** 2)) 
  
# Select centers 
centers = np.array([1, 3, 5]) 
sigma = 1.5 
  
# Calculate RBF values 
H = np.array([[rbf(x, c, sigma) for c in centers] 
              for x in X]) 
  
# Calculate output weights 
weights = np.linalg.pinv(H) @ Y 
  
# Predict output 
output = H @ weights 
  
print("Predicted Output:") 
print(np.round(output, 2)) 
  
print("\nActual Output:") 
print(Y) 
