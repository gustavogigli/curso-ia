import numpy as np
import torch

print("torch", torch.__version__)

# --- tensores: criacao, forma, tipo ---
a = torch.tensor([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
print("forma:", a.shape, "| tipo:", a.dtype, "| ndim:", a.ndim)
print("zeros:", torch.zeros(2, 2).tolist(), "| aleatorio:", torch.randn(2, 2).shape)

# --- operacoes ---
W = torch.tensor([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
print("a @ W =\n", a @ W)
print("broadcasting a + [10, 20, 30] =\n", a + torch.tensor([10.0, 20.0, 30.0]))
print("soma por coluna:", a.sum(dim=0).tolist(), "| media geral:", a.mean().item())

# --- numpy <-> torch ---
n = a.numpy()
print("de volta ao numpy:", type(n).__name__, n.dtype)
print("de numpy (float64) para torch:", torch.from_numpy(np.array([1.0, 2.0])).dtype)

# --- autograd: o mesmo grafo do 12.4, L = (relu(w*x + b) - y)^2 ---
x = torch.tensor(2.0)
y = torch.tensor(3.0)
w = torch.tensor(3.0, requires_grad=True)
b = torch.tensor(-1.0, requires_grad=True)
L = (torch.relu(w * x + b) - y) ** 2
L.backward()
print(f"L = {L.item()} | dL/dw = {w.grad.item()} | dL/db = {b.grad.item()}")

# gradientes acumulam: sem zerar, o segundo backward soma ao primeiro
L2 = (torch.relu(w * x + b) - y) ** 2
L2.backward()
print("sem zerar, dL/dw =", w.grad.item())
w.grad.zero_()
print("depois de zero_(), dL/dw =", w.grad.item())

# --- sem gradiente (inferencia) ---
with torch.no_grad():
    v = w * x + b
print("com no_grad, requires_grad =", v.requires_grad)

# --- gradiente de uma funcao vetorial: f(v) = soma(v^2), df/dv = 2v ---
v = torch.tensor([1.0, -2.0, 3.0], requires_grad=True)
(v**2).sum().backward()
print("grad de soma(v^2):", v.grad.tolist())
