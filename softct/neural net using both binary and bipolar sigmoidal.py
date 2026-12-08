
# Binary and Bipolar Activation Function

x = [0.5, 0.8, 0.3]
w = [0.4, 0.6, 0.2]

yin = round(sum(x[i] * w[i] for i in range(len(x))), 3)

print("Inputs:", x)
print("Weights:", w)
print("Net Input:", yin)

# Binary Activation
y1 = 1 if yin > 0 else 0
print("Binary Output:", y1)

# Bipolar Activation
y2 = 1 if yin > 0 else -1
print("Bipolar Output:", y2)
