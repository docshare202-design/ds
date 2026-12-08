
import numpy as np

# XOR Input and Target
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])

# Sigmoid Function
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

# Initialize Weights and Bias
np.random.seed(42)
W1 = np.random.rand(2, 2)
W2 = np.random.rand(2, 1)
b1 = np.random.rand(1, 2)
b2 = np.random.rand(1, 1)

lr = 0.5

# Training
for epoch in range(10000):
    h = sigmoid(np.dot(X, W1) + b1)
    output = sigmoid(np.dot(h, W2) + b2)

    error = y - output

    d_output = error * output * (1 - output)
    d_hidden = np.dot(d_output, W2.T) * h * (1 - h)

    W2 += np.dot(h.T, d_output) * lr
    b2 += np.sum(d_output, axis=0, keepdims=True) * lr
    W1 += np.dot(X.T, d_hidden) * lr
    b1 += np.sum(d_hidden, axis=0, keepdims=True) * lr

    if epoch % 1000 == 0:
        print("Epoch:", epoch, "Loss:", round(np.mean(error**2), 4))

# Final Predictions
print("\nFinal Predictions:")
for x in X:
    h = sigmoid(np.dot(x, W1) + b1)
    result = sigmoid(np.dot(h, W2) + b2)
    print(x, "=>", np.round(result[0], 2))
