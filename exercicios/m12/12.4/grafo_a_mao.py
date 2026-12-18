from autograd import Valor

# O mesmo grafo do capitulo: L = (relu(w*x + b) - y)^2
x, w, b, y = Valor(2.0), Valor(3.0), Valor(-1.0), Valor(3.0)
a = x * w
z = a + b
h = z.relu()
L = (h - y) ** 2
L.retropropagar()

print(f"a={a.dado}  z={z.dado}  h={h.dado}  L={L.dado}")
print(f"dL/dw = {w.grad}   dL/db = {b.grad}   dL/dx = {x.grad}")
