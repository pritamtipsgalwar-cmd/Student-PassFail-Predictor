import numpy as np

# Training data
X = np.array([
    [2, 40],
    [3, 50],
    [5, 60],
    [6, 70],
    [8, 80],
    [1, 30]
])

y = np.array([0, 0, 1, 1, 1, 0])

weights = np.zeros(2)
bias = 0
lr = 0.01

def step(x):
    return 1 if x >= 0 else 0

# Training
for epoch in range(100):
    for i in range(len(X)):
        linear_output = np.dot(X[i], weights) + bias
        y_pred = step(linear_output)
        error = y[i] - y_pred
        weights[:] = weights + lr * error * X[i]
        bias += lr * error

def predict(hours, attendance):
    result = step(np.dot([hours, attendance], weights) + bias)
    return "PASS" if result == 1 else "FAIL"