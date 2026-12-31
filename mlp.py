import random

lr = 0.01

xs = [-2, -1, 0, 1, 2]
ys = [4, 1, 0, 1, 4]

w1 = random.uniform(-1,1)
b1 = random.uniform(-1,1)
w2 = random.uniform(-1,1)
b2 = random.uniform(-1,1)
v1 = random.uniform(-1,1)
v2 = random.uniform(-1,1)
c = random.uniform(-1,1)

def relu(z):
    if (z < 0):
        return 0
    else:
        return z

def relu_slope(z):
    if (z > 0):
        return 1
    else:
        return 0

def forward(x):
    h1 = relu(w1*x + b1)
    h2 = relu(w2*x + b2)
    out = v1*h1 + v2*h2 + c
    return out

def loss(p, y):
    return (p - y)**2

for step in range(5000):
    total_w1 = 0
    total_b1 = 0
    total_w2 = 0
    total_b2 = 0
    total_v1 = 0
    total_v2 = 0
    total_c = 0
    for i in range(len(xs)):
        #output neuron's value
        out = forward(xs[i])

        z1 = w1*xs[i] + b1
        z2 = w2*xs[i] + b2

        #hidden neurons' values
        h1 = relu(z1)
        h2 = relu(z2)

        #computing the derivatives of loss with respect to the parameters
        dout = 2 * (out - ys[i])
        derLossV1 = dout * h1
        derLossV2 = dout * h2
        derLossC  = dout
        derLossW1 = dout * v1 * relu_slope(z1) * xs[i]
        derLossB1 = dout * v1 * relu_slope(z1)
        derLossW2 = dout * v2 * relu_slope(z2) * xs[i]
        derLossB2 = dout * v2 * relu_slope(z2)

        #finding loss totals for every input 
        total_w1 = total_w1 + derLossW1
        total_b1 = total_b1 + derLossB1
        total_w2 = total_w2 + derLossW2
        total_b2 = total_b2 + derLossB2
        total_v1 = total_v1 + derLossV1
        total_v2 = total_v2 + derLossV2
        total_c  = total_c  + derLossC
    
    #changing the parameters opposite to the average derivative of loss
    w1 = w1 - lr * (total_w1 / len(xs))
    b1 = b1 - lr * (total_b1 / len(xs))
    w2 = w2 - lr * (total_w2 / len(xs))
    b2 = b2 - lr * (total_b2 / len(xs))
    v1 = v1 - lr * (total_v1 / len(xs))
    v2 = v2 - lr * (total_v2 / len(xs))
    c  = c  - lr * (total_c  / len(xs))
    
    #progress output
    total_loss = 0

    if step % 500 == 0:
        print(step)
        for x,y in zip(xs, ys):
            total_loss = total_loss + loss(forward(x), y)
        print(total_loss / len(xs))
