"""Mini-autograd em Python puro. Inspirado no micrograd de Andrej Karpathy
(https://github.com/karpathy/micrograd), mas escrito do zero para o curso."""
import math
import random


class Valor:
    def __init__(self, dado, pais=(), op=""):
        self.dado = float(dado)
        self.grad = 0.0
        self._pais = pais
        self._op = op
        self._volta = lambda: None      # regra local da cadeia, definida por cada operacao

    def __repr__(self):
        return f"Valor(dado={self.dado:.4f}, grad={self.grad:.4f})"

    # ---- operacoes: cada uma guarda como repassar o gradiente aos pais ----
    def __add__(self, outro):
        outro = outro if isinstance(outro, Valor) else Valor(outro)
        saida = Valor(self.dado + outro.dado, (self, outro), "+")

        def volta():
            self.grad += 1.0 * saida.grad
            outro.grad += 1.0 * saida.grad
        saida._volta = volta
        return saida

    def __mul__(self, outro):
        outro = outro if isinstance(outro, Valor) else Valor(outro)
        saida = Valor(self.dado * outro.dado, (self, outro), "*")

        def volta():
            self.grad += outro.dado * saida.grad
            outro.grad += self.dado * saida.grad
        saida._volta = volta
        return saida

    def __pow__(self, k):
        assert isinstance(k, (int, float))
        saida = Valor(self.dado ** k, (self,), f"**{k}")

        def volta():
            self.grad += k * self.dado ** (k - 1) * saida.grad
        saida._volta = volta
        return saida

    def relu(self):
        saida = Valor(max(0.0, self.dado), (self,), "relu")

        def volta():
            self.grad += (1.0 if self.dado > 0 else 0.0) * saida.grad
        saida._volta = volta
        return saida

    def tanh(self):
        t = math.tanh(self.dado)
        saida = Valor(t, (self,), "tanh")

        def volta():
            self.grad += (1 - t**2) * saida.grad
        saida._volta = volta
        return saida

    def exp(self):
        e = math.exp(self.dado)
        saida = Valor(e, (self,), "exp")

        def volta():
            self.grad += e * saida.grad
        saida._volta = volta
        return saida

    def log(self):
        saida = Valor(math.log(self.dado), (self,), "log")

        def volta():
            self.grad += (1.0 / self.dado) * saida.grad
        saida._volta = volta
        return saida

    # ---- atalhos que reaproveitam as operacoes acima ----
    def __neg__(self):
        return self * -1

    def __sub__(self, outro):
        return self + (-outro)

    def __truediv__(self, outro):
        outro = outro if isinstance(outro, Valor) else Valor(outro)
        return self * outro ** -1

    def __radd__(self, outro):
        return self + outro

    def __rmul__(self, outro):
        return self * outro

    def __rsub__(self, outro):
        return (-self) + outro

    def retropropagar(self):
        """Backpropagation: ordena o grafo e aplica a regra da cadeia de tras para frente."""
        ordem, visitados = [], set()

        def visitar(v):
            if id(v) not in visitados:
                visitados.add(id(v))
                for p in v._pais:
                    visitar(p)
                ordem.append(v)          # so entra depois de todos os seus pais
        visitar(self)

        for v in ordem:
            v.grad = 0.0
        self.grad = 1.0                  # dL/dL = 1
        for v in reversed(ordem):
            v._volta()


# ---------------- uma rede pequena (MLP) feita de Valores ----------------
class Neuronio:
    def __init__(self, n_entradas, linear=False):
        self.w = [Valor(random.uniform(-1, 1)) for _ in range(n_entradas)]
        self.b = Valor(0.0)
        self.linear = linear

    def __call__(self, x):
        z = sum((wi * xi for wi, xi in zip(self.w, x)), self.b)
        return z if self.linear else z.tanh()

    def parametros(self):
        return self.w + [self.b]


class MLP:
    def __init__(self, n_entradas, camadas):
        tamanhos = [n_entradas] + camadas
        self.camadas = [
            [Neuronio(tamanhos[i], linear=(i == len(camadas) - 1)) for _ in range(tamanhos[i + 1])]
            for i in range(len(camadas))
        ]

    def __call__(self, x):
        for camada in self.camadas:
            x = [n(x) for n in camada]
        return x[0] if len(x) == 1 else x

    def parametros(self):
        return [p for camada in self.camadas for n in camada for p in n.parametros()]
