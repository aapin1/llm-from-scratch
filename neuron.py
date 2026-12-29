xs = [1,2,3,4]
ys = [3,5,7,9]

w = 4
b = 0

lr = 0.1

def pred(w, x, b):
    return w * x + b

def loss(p, y):
    return (p - y)**2

for step in range(1000):
    for i in range(len(xs)):
        derLossW = 2 * (pred(w,xs[i],b) - ys[i]) * xs[i]
        derLossB = 2 * (pred(w,xs[i],b) - ys[i])
        w = w - lr * derLossW
        b = b - lr * derLossB
        
    #progress output
    total_loss = 0

    if step % 100 == 0:
        print(step)
        for x,y in zip(xs, ys):
            total_loss = total_loss + loss(pred(w,x,b), y)
        print(total_loss / 4)
        print(w)
        print(b)

print(w)
print(b)