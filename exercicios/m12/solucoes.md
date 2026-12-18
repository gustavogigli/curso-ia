# Soluções do módulo 12: Deep learning e transformers

Todos os códigos abaixo foram executados em Python 3.14 com PyTorch 2.16.0 (CPU). Os números impressos podem variar na última casa decimal no seu computador. Rode cada solução na pasta `~\cursos\deep-learning`, com o ambiente ativado. Os programas que leem o corpus precisam dos arquivos `machado_dados.py` e `dados\` do capítulo 12.7 na mesma pasta.

## 12.1 O neurônio e as funções de ativação

**Exercício 1.** $`z = 2\cdot1 + 1\cdot(-1) + 0{,}5 = 1{,}5`$ e $`\sigma(1{,}5)=1/(1+e^{-1{,}5})=0{,}8176`$.

**Exercício 2.** Duas camadas lineares colapsam numa só; com ReLU no meio, a igualdade acaba (a ReLU zera valores negativos, e isso não é uma multiplicação de matriz).

**Exercício 3.** Dez camadas sigmoides multiplicam, no máximo, $`0{,}25^{10}=9{,}5\times10^{-7}`$; com ReLU em $`z>0`$ o fator é $`1^{10}=1`$. A swish $`z\,\sigma(z)`$ tem derivada $`\sigma(z)+z\,\sigma(z)(1-\sigma(z))`$ (regras do produto e da cadeia); em $`z=1`$ vale 0,9277.

```python
import numpy as np
# Ex1
x=np.array([1.0,-1.0]); w=np.array([2.0,1.0]); b=0.5
z=w@x+b; print("z =",z,"sigmoid =",round(1/(1+np.exp(-z)),4))
# Ex2
rng=np.random.default_rng(0)
W1=rng.normal(size=(3,4)); W2=rng.normal(size=(4,2)); x=rng.normal(size=3)
print("lineares iguais:", np.allclose((x@W1)@W2, x@(W1@W2)))
print("com ReLU iguais:", np.allclose(np.maximum(0,x@W1)@W2, x@(W1@W2)))
# Ex3
print("0.25^10 =", 0.25**10, "| 1^10 =", 1.0**10)
sig=lambda z:1/(1+np.exp(-z))
swish=lambda z:z*sig(z)
dswish=lambda z:sig(z)+z*sig(z)*(1-sig(z))
h=1e-5; z=1.0
print("swish' analitica:", round(dswish(z),6), "| numerica:", round((swish(z+h)-swish(z-h))/(2*h),6))
```

**O que você deve ver:**

```text
z = 1.5 sigmoid = 0.8176
lineares iguais: True
com ReLU iguais: False
0.25^10 = 9.5367431640625e-07 | 1^10 = 1.0
swish' analitica: 0.927671 | numerica: 0.927671
```

## 12.2 Redes e o forward pass

**Exercício 1.** 5-8-4-1: $`W^{(1)}`$ é 5x8 e $`b^{(1)}`$ tem 8 números (48 parâmetros); $`W^{(2)}`$ é 8x4 e $`b^{(2)}`$ tem 4 (36); $`W^{(3)}`$ é 4x1 e $`b^{(3)}`$ tem 1 (5). Total: **89**.

**Exercício 2 e 3.**

```python
import numpy as np
print("parametros 5-8-4-1:", (5*8+8)+(8*4+4)+(4*1+1))
rng=np.random.default_rng(0)
tam=[3,4,2,1]; X=rng.normal(size=(5,3)); A=X
for i,(n,h) in enumerate(zip(tam[:-1],tam[1:]),1):
    W=rng.normal(size=(n,h)); b=np.zeros(h)
    Z=A@W+b
    A=np.maximum(0,Z) if i<len(tam)-1 else 1/(1+np.exp(-Z))
    print(f"camada {i}: W {W.shape} b {b.shape} -> saida {A.shape}")
def softmax(Z):
    E=np.exp(Z-Z.max(axis=1,keepdims=True)); return E/E.sum(axis=1,keepdims=True)
Z=rng.normal(size=(4,3))
print("softmax estavel:", np.allclose(softmax(Z),softmax(Z+1000)))
z=2.3; print("K=2 vs sigmoid:", np.isclose(softmax(np.array([[z,0.0]]))[0,0], 1/(1+np.exp(-z))))
```

**O que você deve ver:**

```text
parametros 5-8-4-1: 89
camada 1: W (3, 4) b (4,) -> saida (5, 4)
camada 2: W (4, 2) b (2,) -> saida (5, 2)
camada 3: W (2, 1) b (1,) -> saida (5, 1)
softmax estavel: True
K=2 vs sigmoid: True
```

Para $`K=2`$: $`e^{z}/(e^{z}+e^{0}) = 1/(1+e^{-z})`$, a sigmoid.

## 12.3 Função de perda e gradiente descendente

**Exercício 1.** Com $`w=1{,}5333`$, $`b=0{,}6667`$: erros $`(0{,}2;\ 0{,}7333;\ 0{,}2667)`$; $`\partial L/\partial w=\tfrac23(0{,}2+1{,}4667+0{,}8)=1{,}6444`$; $`\partial L/\partial b=\tfrac23(1{,}2)=0{,}8`$. Então $`w=1{,}5333-0{,}1\times1{,}6444=1{,}3689`$ e $`b=0{,}6667-0{,}08=0{,}5867`$, igual ao passo 2 do programa.

**Exercício 2.** Erros: $`(-0{,}1;\ 0{,}2;\ -0{,}4)`$. MSE $`=(0{,}01+0{,}04+0{,}16)/3=0{,}07`$. Entropia cruzada: $`-(\ln0{,}9+\ln0{,}8+\ln0{,}6)/3=(0{,}1054+0{,}2231+0{,}5108)/3=0{,}2798`$. A entropia cruzada é a preferida porque é a log-verossimilhança de um modelo de probabilidade, pune de forma crescente a confiança errada (o custo vai a infinito quando a probabilidade da classe certa vai a zero) e, com a sigmoid, tem gradiente $`\hat{p}-y`$ que não "achata" (o MSE com sigmoid achata quando o neurônio satura).

**Exercício 3.** Com 5.000 exemplos, a meta de perda 0,45 (a perda mínima neste conjunto fica perto de 0,42):

```python
import numpy as np
p=np.array([.9,.2,.6]); y=np.array([1,0,1])
print("MSE:", round(np.mean((p-y)**2),4), "| CE:", round(-np.mean(y*np.log(p)+(1-y)*np.log(1-p)),4))
rng=np.random.default_rng(0)
n=5000; X=rng.normal(size=(n,2)); p=1/(1+np.exp(-(X@np.array([2.,-1.])+.5))); yb=(rng.random(n)<p).astype(float)
def treinar(batch, lr, alvo=0.45, max_passadas=200):
    w=np.zeros(2); b=0.0; passos=0
    for passada in range(1,max_passadas+1):
        idx=rng.permutation(n)
        for i in range(0,n,batch):
            j=idx[i:i+batch]; ph=1/(1+np.exp(-(X[j]@w+b))); g=ph-yb[j]
            w-=lr*(X[j].T@g)/len(j); b-=lr*g.mean(); passos+=1
        ph=1/(1+np.exp(-(X@w+b))); perda=-np.mean(yb*np.log(ph)+(1-yb)*np.log(1-ph))
        if perda<alvo: return passada,passos,round(perda,4)
    return None
print("lote completo (5000), lr=0.5:", treinar(5000,0.5))
print("mini-batch 32, lr=0.1:      ", treinar(32,0.1))
print("SGD puro (1), lr=0.01:      ", treinar(1,0.01))
```

**O que você deve ver** (dependendo da semente):

```text
MSE: 0.07 | CE: 0.2798
lote completo (5000), lr=0.5: (18, 18, 0.4489)
mini-batch 32, lr=0.1:       (1, 157, 0.4311)
SGD puro (1), lr=0.01:       (1, 5000, 0.4214)
```

Cada tupla é (passadas pelos dados, passos de atualização, perda). O lote completo precisou de 18 passadas e 18 atualizações, bem precisas mas caras (cada uma lê os 5.000 exemplos). O mini-batch chegou lá em uma passada e 157 atualizações. O SGD puro fez 5.000 atualizações ruidosas numa passada só, e sua perda oscila mais. O mini-batch é o equilíbrio usado na prática.

## 12.4 Backpropagation e mini-autograd

**Exercício 1.** Com $`y=8`$: $`d=5-8=-3`$, $`L=9`$. $`\partial L/\partial h=2d=-6`$ (o sinal negativo diz: aumentar $`h`$ **reduz** a perda, porque $`h`$ está abaixo do alvo). Daí $`\partial L/\partial w=-6\times2=-12`$, $`\partial L/\partial b=-6`$, $`\partial L/\partial x=-6\times3=-18`$.

**Exercícios 2 e 3** (usam o `autograd.py` do capítulo na mesma pasta):

```python
import sys; sys.path.insert(0,'/home/user/curso-ia/exercicios/m12/12.4')
import random
from autograd import Valor, MLP
# Ex1 (y=8)
x,w,b,y=Valor(2.),Valor(3.),Valor(-1.),Valor(8.)
L=((x*w+b).relu()-y)**2; L.retropropagar()
print("Ex1: L=",L.dado," dw=",w.grad," db=",b.grad," dx=",x.grad)
# Ex2: sigmoid e entropia cruzada
def sigmoid(v): return (1 + (-v).exp()) ** -1
w1,w2,b=Valor(1.5),Valor(0.9),Valor(-2.5)
z=w1*0.8+w2*2.0+b
L=-(sigmoid(z).log())
L.retropropagar()
print("Ex2: z=",round(z.dado,4)," L=",round(L.dado,4)," dL/dz=",round(z.grad,4)," dL/dw1=",round(w1.grad,4))
# Ex3: checagem numerica no XOR
random.seed(42)
X=[[0.,0.],[0.,1.],[1.,0.],[1.,1.]]; Y=[0.,1.,1.,0.]
rede=MLP(2,[4,1])
def perda():
    return sum((rede(x)-y)**2 for x,y in zip(X,Y))*(1/len(X))
P=perda(); P.retropropagar()
analiticos=[p.grad for p in rede.parametros()]
h=1e-6; pior=0
for p,ga in zip(rede.parametros(),analiticos):
    antigo=p.dado
    p.dado=antigo+h; lmais=perda().dado
    p.dado=antigo-h; lmenos=perda().dado
    p.dado=antigo
    gn=(lmais-lmenos)/(2*h)
    pior=max(pior,abs(ga-gn)/max(1e-8,abs(ga)+abs(gn)))
print("Ex3: maior erro relativo =", f"{pior:.2e}")
```

**O que você deve ver:**

```text
Ex1: L= 9.0  dw= -12.0  db= -6.0  dx= -18.0
Ex2: z= 0.5  L= 0.4741  dL/dz= -0.3775  dL/dw1= -0.302
Ex3: maior erro relativo = 2.79e-08
```

A sigmoid foi montada a partir das operações existentes: $`1/(1+e^{-z})`$ vira `(1 + (-v).exp()) ** -1`. A checagem numérica concorda com a analítica até $`10^{-8}`$.

## 12.5 PyTorch: tensores e autograd

```python
import torch
# Ex1
a=torch.tensor([[1.,2.],[3.,4.]])
print("soma linhas:",a.sum(dim=1).tolist(),"| media colunas:",a.mean(dim=0).tolist(),"| T:",a.T.tolist(),"| forma:",tuple(a.shape))
# Ex2
w=torch.tensor([1.5,0.9],requires_grad=True); b=torch.tensor(-2.5,requires_grad=True)
x=torch.tensor([0.8,2.0])
z=w@x+b; z.retain_grad()
p=torch.sigmoid(z); L=-torch.log(p); L.backward()
print("Ex2: z.grad =",round(z.grad.item(),4),"| w.grad =",[round(v,4) for v in w.grad.tolist()],"| b.grad =",round(b.grad.item(),4))
# Ex3
x=torch.tensor([1.,2.,3.]); y=torch.tensor([2.,3.,5.])
w=torch.tensor(0.,requires_grad=True); b=torch.tensor(0.,requires_grad=True)
for t in range(500):
    L=((w*x+b-y)**2).mean(); L.backward()
    with torch.no_grad():
        w-=0.1*w.grad; b-=0.1*b.grad
    w.grad.zero_(); b.grad.zero_()
print("Ex3: w =",round(w.item(),4),"b =",round(b.item(),4))
```

**O que você deve ver:**

```text
soma linhas: [3.0, 7.0] | media colunas: [2.0, 3.0] | T: [[1.0, 3.0], [2.0, 4.0]] | forma: (2, 2)
Ex2: z.grad = -0.3775 | w.grad = [-0.302, -0.7551] | b.grad = -0.3775
Ex3: w = 1.5 b = 0.3333
```

`retain_grad()` faz o PyTorch guardar o gradiente de um tensor que não é folha. Em Ex3, o `-=` dentro de `torch.no_grad()` altera os parâmetros sem gravar a atualização no grafo.

## 12.6 Treinando uma rede de ponta a ponta

**Exercício 1.** Com os valores do capítulo: erro da reta $`1-0{,}884=11{,}6\%`$; da rede, $`1-0{,}976=2{,}4\%`$. A rede reduz o erro em cerca de 4,8 vezes ($`11{,}6/2{,}4`$).

**Exercício 2** (early stopping, usando as variáveis do `treino_mlp.py`: `Xtr`, `ytr`, `Xva`, `yva` e o `carregador`):

```python
import copy, math, numpy as np, torch, torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset
torch.manual_seed(0); rng=np.random.default_rng(0)
def luas(n,ruido=0.2):
    t=rng.uniform(0,math.pi,n//2); a=np.c_[np.cos(t),np.sin(t)]; b=np.c_[1-np.cos(t),0.5-np.sin(t)]
    X=np.vstack([a,b])+rng.normal(0,ruido,(n,2)); y=np.r_[np.zeros(n//2),np.ones(n//2)]; i=rng.permutation(n)
    return torch.tensor(X[i],dtype=torch.float32),torch.tensor(y[i],dtype=torch.float32)
X,y=luas(3000); Xtr,ytr,Xva,yva=X[:2000],y[:2000],X[2000:2500],y[2000:2500]
car=DataLoader(TensorDataset(Xtr,ytr),batch_size=64,shuffle=True)
m=nn.Sequential(nn.Linear(2,32),nn.ReLU(),nn.Linear(32,32),nn.ReLU(),nn.Linear(32,1))
fn=nn.BCEWithLogitsLoss(); otim=torch.optim.Adam(m.parameters(),lr=0.01)
melhor=float("inf"); melhores=None; paciencia=10; sem=0
for ep in range(1,201):
    m.train()
    for xb,yb in car:
        l=fn(m(xb).squeeze(1),yb); otim.zero_grad(); l.backward(); otim.step()
    m.eval()
    with torch.no_grad(): pv=fn(m(Xva).squeeze(1),yva).item()
    if pv<melhor-1e-6: melhor=pv; melhores=copy.deepcopy(m.state_dict()); sem=0; ep_m=ep
    else:
        sem+=1
        if sem>=paciencia: break
m.load_state_dict(melhores)
print(f"parou na epoca {ep}; melhor epoca {ep_m}; melhor perda valid {melhor:.4f}")
```

**O que você deve ver:** `parou na epoca 18; melhor epoca 8; melhor perda valid 0.0760` (o número da época depende da semente). Em vez de 60 épocas, o treino parou na 18ª e voltou aos pesos da 8ª.

**Exercício 3.**

```python
import numpy as np, torch, torch.nn as nn
from sklearn.linear_model import LogisticRegression
rng=np.random.default_rng(0); torch.manual_seed(0)
def dados(n):
    X=rng.normal(size=(n,5)); y=(X[:,0]*X[:,1]+np.sin(3*X[:,2])-X[:,3]**2>0).astype(np.float32); return X.astype(np.float32),y
Xte,yte=dados(4000)
for n in (200,1000,5000):
    X,y=dados(n)
    lr=LogisticRegression(max_iter=1000).fit(X,y); acc_lr=lr.score(Xte,yte)
    m=nn.Sequential(nn.Linear(5,64),nn.ReLU(),nn.Linear(64,64),nn.ReLU(),nn.Linear(64,1))
    otim=torch.optim.Adam(m.parameters(),lr=0.01); fn=nn.BCEWithLogitsLoss()
    Xt,yt=torch.tensor(X),torch.tensor(y)
    for ep in range(200):
        for i in range(0,n,64):
            l=fn(m(Xt[i:i+64]).squeeze(1),yt[i:i+64]); otim.zero_grad(); l.backward(); otim.step()
    with torch.no_grad(): acc=((m(torch.tensor(Xte)).squeeze(1)>0).float().numpy()==yte).mean()
    print(f"n={n:5d} | regressao logistica {acc_lr:.3f} | rede {acc:.3f}")
```

Requer `pip install scikit-learn`. **O que você deve ver:**

```text
n=  200 | regressao logistica 0.709 | rede 0.839
n= 1000 | regressao logistica 0.712 | rede 0.945
n= 5000 | regressao logistica 0.712 | rede 0.965
```

A fronteira ($`x_1x_2+\sin3x_3-x_4^2>0`$) não é linear, então a regressão logística estaciona em 71%, em qualquer tamanho de amostra: o problema dela é viés, não variância. A rede já ganha com 200 exemplos e melhora com mais dados. Com amostras bem menores a vantagem diminuiria, porque a rede teria mais variância.

## 12.7 Modelo de linguagem de bigramas

**Exercício 1.** `[abaca]`: pares `[a`, `ab`, `ba`, `ac`, `ca`, `a]`. Depois de `a` aparecem `b`, `c` e `]` (uma vez cada), então $`P(\cdot\mid a)=1/3`$ para cada um; `[`, `b` e `c` levam sempre a `a` (probabilidade 1). Probabilidade do texto: $`1\cdot\tfrac13\cdot1\cdot\tfrac13\cdot1\cdot\tfrac13=\tfrac1{27}`$. Perda média por transição (6 transições): $`\ln27/6=3{,}2958/6=0{,}5493`$.

**Exercícios 2 e 3** (precisam do `machado_dados.py` e da pasta `dados\` do capítulo):

```python
import math, torch
from collections import Counter, defaultdict
import torch.nn.functional as F
from machado_dados import carregar
texto=carregar(); cont=Counter(texto)
simbolos=sorted(c for c,n in cont.items() if n>=50); pid={c:i for i,c in enumerate(simbolos)}
ids=[pid[c] for c in texto if c in pid]; corte=int(0.9*len(ids)); tr,va=ids[:corte],ids[corte:]
V=len(simbolos)
# Ex2: trigramas
N=defaultdict(Counter)
for a,b,c in zip(tr,tr[1:],tr[2:]): N[(a,b)][c]+=1
print("contextos distintos no treino:",len(N),"de",V*V,"possiveis")
def perda(dados):
    soma=0.0;n=0
    for a,b,c in zip(dados,dados[1:],dados[2:]):
        cont=N.get((a,b),Counter()); tot=sum(cont.values())
        p=(cont[c]+1)/(tot+V); soma-=math.log(p); n+=1
    return soma/n
print(f"trigramas: perda treino {perda(tr[:300000]):.4f} | valid {perda(va):.4f}")
# Ex3: gradiente converge para a contagem
t=torch.tensor(tr); x,y=t[:-1],t[1:]
Nb=torch.zeros(V,V); Nb.index_put_((x,y),torch.ones(len(x)),accumulate=True)
P=(Nb+1)/(Nb+1).sum(1,keepdim=True)
torch.manual_seed(0)
W=torch.zeros(V,V,requires_grad=True); opt=torch.optim.Adam([W],lr=0.05)
for passo in range(3001):
    ix=torch.randint(len(x),(32768,)); l=F.cross_entropy(W[x[ix]],y[ix]); opt.zero_grad(); l.backward(); opt.step()
Pw=F.softmax(W.detach(),1)
freq=Nb.sum(1).topk(10).indices
print("maior diferenca absoluta nas 10 linhas mais frequentes:", round((Pw[freq]-P[freq]).abs().max().item(),4))
```

**O que você deve ver** (leva alguns minutos, por causa dos laços em Python puro):

```text
contextos distintos no treino: 2108 de 7921 possiveis
trigramas: perda treino 1.9369 | valid 1.9740
maior diferenca absoluta nas 10 linhas mais frequentes: 0.0219
```

O trigrama (contexto de 2 caracteres) baixa a perda de validação de 2,34 (bigrama) para 1,97, com 2.108 dos 7.921 contextos possíveis aparecendo. Isso é a "maldição da dimensionalidade" em ponto pequeno: com contexto de $`k`$ caracteres a tabela tem $`V^k`$ linhas e quase todas ficam vazias. Quanto à convergência, o gradiente descendente chegou a menos de 0,03 de diferença de probabilidade da tabela de contagens, nas linhas mais frequentes.

## 12.8 Embeddings aprendidos

**Exercício 1.** $`50.000\times768=38.400.000`$ parâmetros. Em `float32` (4 bytes): $`153.600.000`$ bytes, ou 153,6 MB (cerca de 146 MiB).

**Exercício 2.** Troque `DIM` na linha `V, CONTEXTO, DIM = len(simbolos), 6, 10`. Resultados de uma execução (perda de validação no passo 3.000, medida em um lote de 4.096 exemplos, portanto ruidosa em cerca de 0,05):

| `DIM` | Parâmetros | Perda de validação |
| --- | --- | --- |
| 2 | 20.667 | 2,177 |
| 5 | 24.534 | 1,977 |
| 10 | 30.979 | 1,926 |
| 20 | 43.869 | 1,790 |

O ganho de ir de 2 para 5 dimensões é grande; depois cada dobra rende menos, e a diferença entre 10 e 20 está no limite do que o ruído da medição permite afirmar. Para uma conclusão firme, repita com várias sementes e meça a validação num trecho maior.

**Exercício 3.** Troque `CONTEXTO` por 12 e 24: parâmetros 42.979 e 66.979; perda de validação 1,880 e 1,953 (contra 1,926 com contexto 6). Contexto maior não melhorou de forma clara: a camada oculta recebe $`k\cdot d`$ números, então os parâmetros dela crescem linearmente com o contexto, e, com os mesmos 3.000 passos, a rede provavelmente não tem tempo de aproveitar as posições distantes (hipótese; confirme treinando por mais passos). A atenção resolve os dois problemas: o número de parâmetros não depende do contexto (a mesma $`\mathbf{W}_Q,\mathbf{W}_K,\mathbf{W}_V`$ vale para todas as posições) e cada posição escolhe, com pesos dependentes do conteúdo, quais posições passadas consultar.

## 12.9 Self-attention

**Exercício 1.** Linha 2 de $`\mathbf{Q}\mathbf{K}^\top/\sqrt2`$: $`(0;\ 0{,}7071;\ 0{,}7071)`$. Exponenciais: $`(1;\ 2{,}0281;\ 2{,}0281)`$, soma 5,0562; pesos $`(0{,}1978;\ 0{,}4011;\ 0{,}4011)`$. Saída: $`0{,}1978\cdot(2,0)+0{,}4011\cdot(0,4)+0{,}4011\cdot(2,2)=(0{,}3956+0{,}8022;\ 1{,}6044+0{,}8022)=(1{,}1978;\ 2{,}4066)`$ (o programa mostra 2,4067 por arredondamento).

**Exercícios 2 e 3.**

```python
import math, torch, torch.nn.functional as F
torch.set_printoptions(precision=4,sci_mode=False)
I=torch.eye(2); V=10*torch.eye(2)
def att(Q,K,V,causal=False):
    s=Q@K.transpose(-2,-1)/math.sqrt(Q.shape[-1])
    if causal:
        T=s.shape[-1]; s=s.masked_fill(torch.tril(torch.ones(T,T))==0,float("-inf"))
    return F.softmax(s,-1)@V
print("Ex2 normal:\n",att(I,I,V)); print("Ex2 Q,K x10:\n",att(10*I,10*I,V))
torch.manual_seed(0)
q,k,v=(torch.randn(2,4,5,8) for _ in range(3))
print("Ex3 igual ao PyTorch:", torch.allclose(att(q,k,v,True),F.scaled_dot_product_attention(q,k,v,is_causal=True),atol=1e-5))
```

**O que você deve ver:**

```text
Ex2 normal:
 tensor([[6.6976, 3.3024],
        [3.3024, 6.6976]])
Ex2 Q,K x10:
 tensor([[10.0000,  0.0000],
        [ 0.0000, 10.0000]])
Ex3 igual ao PyTorch: True
```

Multiplicar $`\mathbf{Q}`$ e $`\mathbf{K}`$ por 10 multiplica as pontuações por 100 (de 1 para 100), e o softmax satura: um peso vira 1 e o outro 0, a atenção vira um "PROCV" duro, e o gradiente some. É o que aconteceria com $`d_k`$ grande sem a divisão por $`\sqrt{d_k}`$.

## 12.10 A arquitetura transformer completa

**Exercício 1.** $`12\times256^2+13\times256=786.432+3.328=789.760`$ parâmetros; em `float32`, 3,16 MB.

**Exercícios 2 e 3** (use a classe `Bloco` do `bloco_transformer.py` do capítulo):

```python
import time, torch, torch.nn as nn, torch.nn.functional as F
import sys; sys.path.insert(0,'/home/user/curso-ia/exercicios/m12/12.10')
print("Ex1:", 12*256*256+13*256, "parametros;", (12*256*256+13*256)*4/1e6, "MB em float32")
import importlib.util
src=open('/home/user/curso-ia/exercicios/m12/12.10/bloco_transformer.py').read().split("torch.manual_seed(0)")[0]
exec(src)
torch.manual_seed(0)
emp=nn.Sequential(*[Bloco(64,4) for _ in range(4)])
for T in (64,256):
    x=torch.randn(1,T,64)
    with torch.no_grad():
        emp(x); t=time.time()
        for _ in range(20): emp(x)
    print(f"Ex2: T={T} -> {(time.time()-t)/20*1000:.2f} ms por forward; saida {tuple(emp(x).shape)}")
class GPT(nn.Module):
    def __init__(s,V,T,d,L,h,tie):
        super().__init__(); s.tok=nn.Embedding(V,d); s.pos=nn.Embedding(T,d)
        s.blocos=nn.Sequential(*[Bloco(d,h) for _ in range(L)]); s.ln=nn.LayerNorm(d)
        s.cabeca=nn.Linear(d,V,bias=False)
        if tie: s.cabeca.weight=s.tok.weight
    def forward(s,idx):
        x=s.tok(idx)+s.pos(torch.arange(idx.shape[1])); return s.cabeca(s.ln(s.blocos(x)))
for tie in (True,False):
    m=GPT(50257,1024,768,12,12,tie)
    print(f"Ex3: tie={tie}: {sum(p.numel() for p in m.parameters()):,}")
```

**O que você deve ver** (os tempos variam de máquina para máquina):

```text
Ex1: 789760 parametros; 3.15904 MB em float32
Ex2: T=64 -> 1.20 ms por forward; saida (1, 64, 64)
Ex2: T=256 -> 3.69 ms por forward; saida (1, 256, 64)
Ex3: tie=True: 124,439,808
Ex3: tie=False: 163,037,184
```

No Ex2, com $`d=64`$ o tempo cresce menos que o comprimento (4 vezes mais $`T`$, 3 vezes mais tempo) porque o custo fixo domina. Aumente `d` para 256 e $`T`$ até 2.048 para ver o termo $`T^2`$ aparecer. No Ex3, sem compartilhar a cabeça com o embedding, o modelo tem $`50.257\times768=38.597.376`$ parâmetros a mais: 163.037.184.

## 12.11 Tokenização BPE

**Exercício 1.** Palavras `abab_`, `ab_`, `aab_`. Pares: `(a,b)` 4 vezes, `(b,_)` 3, `(b,a)` 1, `(a,a)` 1. Fusão 1: `a+b` vira `ab` (4); palavras: `ab ab _`, `ab _`, `a ab _`. Fusão 2: `(ab,_)` aparece 3 vezes: `ab_`; palavras: `ab ab_`, `ab_`, `a ab_`. Fusão 3: `(ab, ab_)` e `(a, ab_)` empatam com 1; o programa fica com o primeiro encontrado, `ab`+`ab_` vira `abab_`. Vocabulário final: `a`, `b`, `_`, `ab`, `ab_`, `abab_`.

**Exercício 2.**

```python
import sys; sys.path.insert(0,'/home/user/curso-ia/exercicios/m12/12.11')
from bpe import *
from bpe import _reaplicar
palavras={tuple("abab_"):1,tuple("ab_"):1,tuple("aab_"):1}
for k in range(3):
    par,f=contar_pares(palavras).most_common(1)[0]; novo=par[0]+par[1]; palavras=_reaplicar(palavras,par,novo)
    print(f"fusao {k+1}: {par} x{f} ->", [" ".join(s) for s in palavras])
from machado_dados import carregar
texto=carregar()[:400_000]; ant=None
for n in (0,50,200,1000):
    f=treinar(texto,n); t=len(codificar(texto,f))
    print(f"{n:5d} fusoes | vocab {256+n:5d} | {t:7,} tokens | {len(texto.encode())/t:.2f} bytes/token", "" if ant is None else f"| economia vs anterior: {(ant-t)/ant*100:.1f}%"); ant=t
```

**O que você deve ver:**

```text
fusao 1: ('a', 'b') x4 -> ['ab ab _', 'ab _', 'a ab _']
fusao 2: ('ab', '_') x3 -> ['ab ab_', 'ab_', 'a ab_']
fusao 3: ('ab', 'ab_') x1 -> ['abab_', 'ab_', 'a ab_']
    0 fusoes | vocab   256 | 411,633 tokens | 1.00 bytes/token 
   50 fusoes | vocab   306 | 276,043 tokens | 1.49 bytes/token | economia vs anterior: 32.9%
  200 fusoes | vocab   456 | 203,911 tokens | 2.02 bytes/token | economia vs anterior: 26.1%
 1000 fusoes | vocab  1256 | 138,132 tokens | 2.98 bytes/token | economia vs anterior: 32.3%
```

(Rode na pasta com `bpe.py` e `machado_dados.py`; o programa tem a função `_reaplicar` com sublinhado, importada de forma explícita.) Para ver os retornos decrescentes, calcule a economia **por fusão**: nas 50 primeiras, 135.590 tokens a menos, ou cerca de 2.700 por fusão; nas fusões 51 a 200, 72.132 tokens a menos, cerca de 480 por fusão; nas fusões 201 a 1.000, 65.779 a menos, cerca de 82 por fusão (0,04% dos tokens). Cada fusão nova rende cada vez menos: a de número 1.000 já economiza menos de 0,1% dos tokens.

**Exercício 3.** Esboço: codifique o texto com `codificar(texto, fusoes)` e converta os pedaços de bytes em ids; o vocabulário passa a ser `256 + 500`; o embedding passa a ter 756 linhas; no `mini_gpt.py`, troque `preparar_dados` por essa codificação. Perda por byte $`=`$ perda por token $`/`$ (bytes por token); só assim as duas perdas são comparáveis, porque os dois modelos preveem o mesmo texto. Como o contexto de 128 **tokens** cobre mais texto que 128 caracteres (cerca de 2,5 vezes, com 500 fusões), o modelo de BPE costuma obter perda por byte menor com o mesmo número de passos.

## 12.12 Mini-GPT do zero

**Exercício 1.** Mesmo modelo treinado, começo "Capitu", 200 caracteres:

| Temperatura | Amostra (início) |
| --- | --- |
| 0,3 | `Capitu a para o que esta de a procura outra. Não fica não de se a me de com a conselhor de a minha do com a moça...` |
| 0,8 | `Capitu leita e primeirou acabar aconto. Estácio na aqui todas ao ter justo, Jorge escovas obrigal e o e muito se há...` |
| 1,3 | `Capituna. Nada primeirou acabapé, pode aquilo panfei. Rubião, ao ter justo, Jogo a Bem, De apô-la proa casa...` |

Com 0,3 o texto é repetitivo e conservador (muito "de a", "com a"): só escolhe os caracteres mais prováveis. Com 1,3 as palavras ficam mais inventadas, com mais nomes próprios e pontuação. A fórmula explica: dividir os logits por $`\tau<1`$ amplia as diferenças (o softmax concentra no máximo); por $`\tau>1`$ as achata (as probabilidades ficam mais parecidas).

**Exercício 2.** Remova a linha `pontos = pontos.masked_fill(...)` da classe `Atencao` e treine `--preset cpu-rapido --passos 300` nas duas versões. Perda de treino no passo 200:

| Versão | Treino | Validação |
| --- | --- | --- |
| Com máscara causal | 2,293 | 2,279 |
| **Sem** máscara causal | **1,113** | **1,096** |

Sem a máscara, cada posição enxerga o próprio alvo (o caractere seguinte está na mesma janela, só deslocado) e a rede aprende a **copiá-lo** em vez de prever. A perda cai "milagrosamente" pela metade, mas na hora de gerar texto, quando o futuro não existe, o modelo não sabe fazer nada. A validação também cai, porque o vazamento acontece lá também. Lição: perda baixa demais é sinal de vazamento, não de gênio. É o teste de causalidade do 12.10.

**Exercício 3.** Não há resposta única; o que vale é registrar parâmetros, tempo total, perda de treino e perda de validação, e comparar só modelos avaliados nos **mesmos** dados. Hipóteses para testar: (a) os contos têm estilo e tamanho diferentes dos romances, então a perda não é comparável à do modelo treinado nos romances; (b) o BPE de 500 fusões vê cerca de 2,5 vezes mais texto no mesmo contexto; (c) dobrar `n_layer` aumenta o custo por passo e pode ou não melhorar a perda no mesmo número de passos, e o ganho por tempo de relógio pode ser menor.

## 12.13 Escala

**Exercício 1.** $`C=6\times7\times10^{9}\times2\times10^{12}=8{,}4\times10^{22}`$ FLOPs. Com 989 teraFLOPS e MFU 40%, são $`8{,}4\times10^{22}/(3{,}96\times10^{14})=2{,}12\times10^{8}`$ segundos, ou 58.982 horas-GPU. Tokens por parâmetro: $`2\times10^{12}/7\times10^9=286`$, quase 14 vezes o ótimo do Chinchilla: um modelo pequeno treinado por muito tempo, pensando no custo de inferência.

**Exercício 2.** $`100^{-0{,}076}=0{,}7047`$: a perda cai cerca de 30%. De 3,0 para $`3{,}0\times0{,}7047=2{,}114`$.

**Exercício 3.**

```python
import math
# Ex1
N,D=7e9,2e12; C=6*N*D; seg=C/(989e12*0.4)
print(f"Ex1: C={C:.2e} FLOPs | {seg/3600:,.0f} horas-GPU | {D/N:.0f} tokens/param")
# Ex2
f=100**-0.076; print(f"Ex2: fator {f:.4f} | perda 3.0 -> {3.0*f:.3f}")
# Ex3
E_,A,B,al,be=1.69,406.4,410.7,0.34,0.28
L=lambda N,D:E_+A/N**al+B/D**be
for C in (1e21,1e23,1e25):
    melhor=min(((L(N,C/(6*N)),N) for N in [10**(6+i*0.001) for i in range(0,6000)]))
    N=melhor[1]; D=C/(6*N); N20=math.sqrt(C/120)
    print(f"C={C:.0e}: otimo N={N:.2e} D={D:.2e} (D/N={D/N:.0f}) L={melhor[0]:.3f} | regra 20:1 N={N20:.2e} L={L(N20,20*N20):.3f}")
```

**O que você deve ver:**

```text
Ex1: C=8.40e+22 FLOPs | 58,982 horas-GPU | 286 tokens/param
Ex2: fator 0.7047 | perda 3.0 -> 2.114
C=1e+21: otimo N=1.82e+09 D=9.14e+10 (D/N=50) L=2.329 | regra 20:1 N=2.89e+09 L=2.335
C=1e+23: otimo N=1.46e+10 D=1.14e+12 (D/N=78) L=2.005 | regra 20:1 N=2.89e+10 L=2.012
C=1e+25: otimo N=1.17e+11 D=1.43e+13 (D/N=122) L=1.845 | regra 20:1 N=2.89e+11 L=1.851
```

Com a forma paramétrica ajustada por Hoffmann et al. (os expoentes $`\alpha=0{,}34`$ e $`\beta=0{,}28`$ são diferentes), o ótimo **não** é uma razão fixa de 20: $`D/N`$ sobe de 50 para 122 conforme $`C`$ cresce (consistente com os expoentes da abordagem 3 do artigo, $`a=0{,}46`$ e $`b=0{,}54`$: os dados devem crescer um pouco mais rápido que os parâmetros). O mais importante é que a diferença de perda entre o ótimo e a regra 20:1 é pequena (0,006 nos três casos): o mínimo é plano, então errar um pouco na proporção custa pouco. A função `L` aqui é o ajuste do artigo, não um modelo medido.
