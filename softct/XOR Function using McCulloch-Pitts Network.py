
# XOR Function using McCulloch-Pitts Network

x1 = [0, 0, 1, 1]
x2 = [0, 1, 0, 1]

# Hidden Layer
z1 = [1 if a - b >= 1 else 0 for a, b in zip(x1, x2)]
z2 = [1 if b - a >= 1 else 0 for a, b in zip(x1, x2)]

# Output Layer (OR)
y = [1 if a + b >= 1 else 0 for a, b in zip(z1, z2)]

print("X1:", x1)
print("X2:", x2)
print("Hidden Z1:", z1)
print("Hidden Z2:", z2)
print("XOR Output:", y)

print("\nX1 X2 | Y")
for a, b, out in zip(x1, x2, y):
    print(a, b, " |", out)
