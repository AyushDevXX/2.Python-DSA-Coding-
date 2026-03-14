
# implementation of stochastic gradient descent
import numpy as np

def stochastic_grad_des(x, y):
    m, n = x.shape
    w = np.zeros(n)
    b = 0
    learning_rate = 0.01

    iterations = 1000

    cost_lst = list()
    w_lst = list()
    b_lst = list()
    for i in range(iterations):

        idx = np.random.randint(0, m)

        x_i = x[idx]
        y_i = y[idx]

        y_pred = np.dot(x_i, w.T) + b

        cost = (y_pred - y_i) ** 2

        dw = 2 * x_i * (y_pred - y_i)  # cost function ka differentiation with respect to weights
        db = 2 * (y_pred - y_i)     # cost function ka differentiation with respect to bias

        w = w - learning_rate * dw
        b = b - learning_rate * db

        print(f"cost: {int(cost)}    weight: {w}    bias: {b}")
        cost_lst.append(int(cost))
        w_lst.append(w)
        b_lst.append(int(b))





x = np.array([[1, 2],  
              [2, 3],  
              [3, 4],
              [4, 5],  
              [5, 6]]) 

y = np.array([5, 7, 9, 11, 13])  

stochastic_grad_des(x, y)