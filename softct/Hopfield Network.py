#Write a program for Hopfield Network. 
import numpy as np 
print(" ") 
  
# Define training patterns 
patterns = np.array([ 
    [1, -1, 1, -1], 
    [-1, 1, -1, 1] 
]) 
  
# Initialize weight matrix 
W = np.zeros((4, 4)) 
  
# Calculate weights 
for p in patterns: 
    W = W + np.outer(p, p) 
  
# Remove self-connections 
np.fill_diagonal(W, 0) 
  
print("Weight Matrix:") 
print(W) 
  
# Initial neuron values 
state = np.array([1, -1, -1, -1]) 
  
print("\nInitial State:") 
print(state) 
  
# Update neurons 
for i in range(5): 
    for j in range(4): 
        net = np.dot(W[j], state) 
  
        if net > 0: 
            state[j] = 1 
        elif net < 0: 
            state[j] = -1 
  
    print("Iteration", i + 1, ":", state) 
  
print("\nFinal Stable State:") 
print(state)
