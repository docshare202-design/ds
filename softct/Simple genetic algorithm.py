#Implementation of Simple genetic algorithm. 

import random 
print(" ") 
# Generate initial population 
population = ['00101', '01010', '01100', '10000'] 
  
# Fitness function 
def fitness(chromosome): 
    x = int(chromosome, 2) 
    return x * x 
  
# Display initial population 
print("Initial Population:") 
for p in population: 
    print(p, "Fitness:", fitness(p)) 
  
# Selection 
population.sort(key=fitness, reverse=True) 
parent1 = population[0] 
parent2 = population[1] 
  
print("\nSelected Parents:") 
print(parent1) 
print(parent2) 
  
# Single point crossover 
point = 2 
child1 = parent1[:point] + parent2[point:] 
child2 = parent2[:point] + parent1[point:] 
  
print("\nAfter Crossover:") 
print(child1) 
print(child2) 
  
# Mutation 
child1 = list(child1) 
child1[0] = '1' if child1[0] == '0' else '0' 
child1 = ''.join(child1) 
  
print("\nAfter Mutation:") 
print(child1) 
  
# Calculate fitness 
print("Final Fitness:", fitness(child1))
