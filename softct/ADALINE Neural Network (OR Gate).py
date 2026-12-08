
import matplotlib.pyplot as plt

# ADALINE Neural Network (OR Gate)

X = [[0, 0], [0, 1], [1, 0], [1, 1]]
t = [-1, 1, 1, 1]

w1 = w2 = b = 0
lr = 0.1
losses = []

for epoch in range(20):
    errors = []

    for x, target in zip(X, t):
        y = x[0]*w1 + x[1]*w2 + b
        error = target - y

        errors.append(error**2)
        w1 += lr * error * x[0]
        w2 += lr * error * x[1]
        b += lr * error

    loss = sum(errors) / len(errors)
    losses.append(loss)
    print("Epoch:", epoch+1, "Loss:", round(loss, 4))

print("\nFinal Weights:", w1, w2)
print("Final Bias:", b)

print("\nPredictions:")
for x in X:
    y = x[0]*w1 + x[1]*w2 + b
    print(x, "->", 1 if y >= 0 else -1)

# Plot Loss Graph
plt.plot(losses)
plt.title("ADALINE Training Loss")
plt.xlabel("Epochs")
plt.ylabel("Mean Squared Error")
plt.grid(True)
plt.show()
