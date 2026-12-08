 
# Hebb's Learning Rule

x1 = [1, -1, 1, -1]
x2 = [1, -1, -1, 1]
y = [-1, 1, -1, -1]

w1 = w2 = b = 0

for i in range(4):
    w1 += x1[i] * y[i]
    w2 += x2[i] * y[i]
    b += y[i]

print("Final Weight W1:", w1)
print("Final Weight W2:", w2)
print("Final Bias:", b)
