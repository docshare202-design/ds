
# Perceptron Neural Network (AND Gate)

inputs = [[0, 0], [0, 1], [1, 0], [1, 1]]
targets = [0, 0, 0, 1]

w1 = w2 = b = 0
lr = 0.1

for epoch in range(4):
    for x, target in zip(inputs, targets):
        y = 1 if (x[0]*w1 + x[1]*w2 + b) >= 0 else 0
        error = target - y

        w1 += lr * error * x[0]
        w2 += lr * error * x[1]
        b += lr * error

    print("Epoch:", epoch + 1, "Weights:", w1, w2, "Bias:", b)

print("\nTesting Perceptron:")
for x in inputs:
    y = 1 if (x[0]*w1 + x[1]*w2 + b) >= 0 else 0
    print(x, "->", y)
