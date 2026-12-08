#Write a program for Hopfield network model for associative memory. 
 
import numpy as np 
print(" ") 
  
# Store a pattern in memory 
pattern = np.array([1, -1, 1, -1]) 
  
# Calculate weight matrix 
W = np.outer(pattern, pattern) 
  
# Remove self-connections 
np.fill_diagonal(W, 0) 
  
print("Weight Matrix:") 
print(W) 
  
# Give a noisy pattern as input 
input_pattern = np.array([1, -1, -1, -1]) 
  
print("\nInput Pattern:") 
print(input_pattern) 
  
# Recall the stored pattern 
output = np.sign(np.dot(W, input_pattern)) 
  
print("\nRecalled Pattern:") 
print(output) 
  
# Check result 
if np.array_equal(output, pattern): 
    print("Pattern successfully recalled!") 
else: 
    print("Pattern not recalled!")
