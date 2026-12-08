
# Binary Activation Function

x = [0.5, 0.8, 0.3]       # Inputs
w = [0.4, 0.6, 0.2]       # Weights
b = 0.1                   # Bias

temp = [x[i] * w[i] for i in range(len(x))]

yin = round(sum(temp), 3) + b

print("Inputs:", x)
print("Weights:", w)
print("Bias:", b)
print("Net Input:", yin)

# Binary Activation
y = 1 if yin > 0 else 0

print("Output:", y)
