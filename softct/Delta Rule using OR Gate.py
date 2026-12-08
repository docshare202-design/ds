
# Delta Rule using OR Gate

X = [[0, 0], [0, 1], [1, 0], [1, 1]]
t = [0, 1, 1, 1]

w = [0, 0]
b = 0
eta = 0.1

for epoch in range(10):
    error_sum = 0

    for x, target in zip(X, t):
        y = sum(w[i] * x[i] for i in range(2)) + b
        error = target - y

        for i in range(2):
            w[i] += eta * error * x[i]

        b += eta * error
        error_sum += error ** 2

    print("Epoch:", epoch + 1, "Weights:", w, "Bias:", round(b, 4))

print("\nFinal Weights:", w)
print("Final Bias:", round(b, 4))

print("\nTesting:")
for x in X:
    y = sum(w[i] * x[i] for i in range(2)) + b
    print(x, "->", round(y, 3), "->", 1 if y >= 0.5 else 0)
