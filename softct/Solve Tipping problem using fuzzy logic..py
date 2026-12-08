#Solve Tipping problem using fuzzy logic. 
 
#!pip install scikit-fuzzy 
  
import numpy as np 
import skfuzzy as fuzz 
from skfuzzy import control as ctrl 
print(" ") 
  
# Define input and output variables 
food = ctrl.Antecedent(np.arange(0, 11, 1), 'food') 
service = ctrl.Antecedent(np.arange(0, 11, 1), 'service') 
tip = ctrl.Consequent(np.arange(0, 26, 1), 'tip') 
  
# Define fuzzy membership functions 
food['poor'] = fuzz.trimf(food.universe, [0, 0, 5]) 
food['good'] = fuzz.trimf(food.universe, [0, 5, 10]) 
food['excellent'] = fuzz.trimf(food.universe, [5, 10, 10]) 
  
service['poor'] = fuzz.trimf(service.universe, [0, 0, 5]) 
service['good'] = fuzz.trimf(service.universe, [0, 5, 10]) 
service['excellent'] = fuzz.trimf(service.universe, [5, 10, 10]) 
  
tip['low'] = fuzz.trimf(tip.universe, [0, 0, 13]) 
tip['medium'] = fuzz.trimf(tip.universe, [0, 13, 25]) 
tip['high'] = fuzz.trimf(tip.universe, [13, 25, 25]) 
  
# Define fuzzy rules 
rule1 = ctrl.Rule(food['poor'] | service['poor'], tip['low']) 
rule2 = ctrl.Rule(service['good'], tip['medium']) 
rule3 = ctrl.Rule(food['excellent'] | service['excellent'], 
tip['high']) 
  
# Create control system 
tipping_ctrl = ctrl.ControlSystem([rule1, rule2, rule3]) 
tipping = ctrl.ControlSystemSimulation(tipping_ctrl) 
  
# Give input values 
tipping.input['food'] = 8 
tipping.input['service'] = 9 
  
# Calculate tip 
tipping.compute() 
  
print("Food Quality:", 8) 
print("Service Quality:", 9) 
print("Recommended Tip:", round(tipping.output['tip'], 2), "%") 
