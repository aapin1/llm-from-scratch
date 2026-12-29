xs = [-2, -1, 0, 1, 2]
ys = [ 4,  1, 0, 1, 4]

w = 4
b = 0

lr = 0.1

def pred(w, x, b):
    return w * x + b

def loss(p, y):
    return (p - y)**2

for step in range(1000):
    total_w = 0
    total_b = 0
    for i in range(len(xs)):
        derLossW = 2 * (pred(w,xs[i],b) - ys[i]) * xs[i]
        derLossB = 2 * (pred(w,xs[i],b) - ys[i])
        total_w = total_w + derLossW
        total_b = total_b + derLossB
    
    w = w - lr * (total_w / len(xs))
    b = b - lr * (total_b / len(xs))
    
    #progress output
    total_loss = 0

    if step % 100 == 0:
        print(step)
        for x,y in zip(xs, ys):
            total_loss = total_loss + loss(pred(w,x,b), y)
        print(total_loss / len(xs))
        print(w)
        print(b)

print(w)
print(b)