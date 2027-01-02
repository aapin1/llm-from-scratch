#computes derivatives automatically, essentially mlp.py but automated 
class Value:
    def __init__(self, data):
        self.grad = 0
        self.data = data
        self._prev = ()
        self._backward = lambda: None

    #auto finds '+' symbol and calls function
    #every + or * returns a new Value that remembers inputs
    #and its own derivative rule
    def __add__(self, other):
        c = Value(self.data + other.data)
        c._prev = (self, other)

        def _backward():
            #derivative of loss with respect to self
            self.grad = self.grad + 1 * c.grad
            #derivative of loss with respect to other
            other.grad = other.grad + 1 * c.grad
        
        c._backward = _backward
        return c

    def __mul__(self, other):
        c = Value(self.data * other.data)
        c._prev = (self, other)

        def _backward():
            #derivative of loss with respect to self
            self.grad = self.grad + other.data * c.grad
            #derivative of loss with respect to other
            other.grad = other.grad + self.data * c.grad
        
        c._backward = _backward
        return c

    #orders the operations through topological sort
    #every alue gets .grad = dL/d(that value)
    def create_topo(self, topo, visited):
        if self not in visited:
            if self._prev:
                for value in self._prev:
                    value.create_topo(topo, visited)
            visited.add(self)
            topo.append(self)

    def backward(self):
        visited = set()
        topo = []
        self.create_topo(topo, visited)
        self.grad = 1
        for value in reversed(topo):
            value._backward()
    


        
a = Value(2)
b = Value(3)
c = a * b
L = c + Value(1)
#print (L.data)
#print(L._prev)

#L.grad = 1
#L._backward()
#c._backward()
L.backward()
print(a.grad, b.grad)

