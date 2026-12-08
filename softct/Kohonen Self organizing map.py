#Kohonen Self organizing map. 
 
import numpy as np 
print(" ") 
  
# Input data 
data = np.array([ 
    [1, 1], 
    [1, 0], 
    [0, 1], 
    [5, 5], 
    [5, 4], 
    [4, 5] 
]) 
  
# Initialize weights randomly 
np.random.seed(10) 
weights = np.random.rand(2, 2) 
  
# Training 
for epoch in range(10): 
    for x in data: 
  
        # Calculate distance 
        distances = np.linalg.norm(weights - x, axis=1) 
  
        # Find Best Matching Unit 
        bmu = np.argmin(distances) 
  
        # Update weights 
        weights[bmu] = weights[bmu] + 0.5 * (x - weights[bmu]) 
  
print("Final Weights:") 
print(weights) 
  
# Display clusters 
print("\nCluster Assignment:") 
  
for x in data: 
    distances = np.linalg.norm(weights - x, axis=1) 
    cluster = np.argmin(distances) 
    print(x, "belongs to Cluster", cluster + 1)
