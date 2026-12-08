
# MADALINE Neural Network (OR Gate)

X = [[0, 0], [0, 1], [1, 0], [1, 1]]
t = [-1, 1, 1, 1]

lr = 0.1

w1 = [0.5, 0.5]
w2 = [-0.5, -0.5]
b1 = -0.5
b2 = 0.5

for epoch in range(20):
    for x, target in zip(X, t):
        z1 = x[0]*w1[0] + x[1]*w1[1] + b1
        z2 = x[0]*w2[0] + x[1]*w2[1] + b2

        a1 = 1 if z1 >= 0 else -1
        a2 = 1 if z2 >= 0 else -1

        output = 1 if a1 + a2 > 0 else -1

        if output != target:
            if a1 != target:
                error = target - a1
                for i in range(2):
                    w1[i] += lr * error * x[i]
                b1 += lr * error
            else:
                error = target - a2
                for i in range(2):
                    w2[i] += lr * error * x[i]
                b2 += lr * error

    print("Epoch:", epoch+1, "W1:", w1, "W2:", w2)

print("\nFinal Predictions:")
for x in X:
    z1 = sum(x[i]*w1[i] for i in range(2)) + b1
    z2 = sum(x[i]*w2[i] for i in range(2)) + b2

    a1 = 1 if z1 >= 0 else -1
    a2 = 1 if z2 >= 0 else -1

    y = 1 if a1 + a2 > 0 else -1
    print(x, "->", y)
