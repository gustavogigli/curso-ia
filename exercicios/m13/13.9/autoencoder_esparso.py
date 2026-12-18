"""13.9: um autoencoder esparso (sparse autoencoder) de brinquedo recuperando "features" em superposicao.
Geramos dados em que 12 conceitos (features) esparsos sao comprimidos em apenas 6 dimensoes
("neuronios"). O autoencoder, com 12 unidades, aprende a desfazer a mistura.
Rode: python autoencoder_esparso.py   (PyTorch, CPU, ~20 s)"""
import torch
import torch.nn as nn

torch.manual_seed(0)
N_FEAT, N_DIM, N_LAT = 12, 6, 12

# Cada feature real tem uma direcao fixa no espaco de 6 dimensoes (mais features que dimensoes)
direcoes = torch.randn(N_FEAT, N_DIM)
direcoes = direcoes / direcoes.norm(dim=1, keepdim=True)


def amostra(n, prob=0.04):
    """Cada conceito aparece com prob 4% (esparso), com intensidade entre 0 e 1."""
    ativo = (torch.rand(n, N_FEAT) < prob).float()
    inten = torch.rand(n, N_FEAT)
    verdade = ativo * inten
    return verdade @ direcoes, verdade   # (n, 6) o que o "modelo" enxerga, (n, 12) a verdade


class SAE(nn.Module):
    def __init__(self):
        super().__init__()
        self.enc = nn.Linear(N_DIM, N_LAT)
        self.dec = nn.Linear(N_LAT, N_DIM, bias=False)

    def forward(self, x):
        z = torch.relu(self.enc(x))       # as "features" aprendidas (esparsas e >= 0)
        return self.dec(z), z


def treina(l1, passos=6000):
    sae = SAE()
    opt = torch.optim.Adam(sae.parameters(), lr=3e-3)
    for _ in range(passos):
        x, _ = amostra(512)
        rec, z = sae(x)
        perda = ((rec - x) ** 2).mean() + l1 * z.abs().mean()   # reconstrucao + penalidade de esparsidade
        opt.zero_grad()
        perda.backward()
        opt.step()
        with torch.no_grad():               # truque padrao: colunas do decodificador com norma 1
            sae.dec.weight /= sae.dec.weight.norm(dim=0, keepdim=True)
    return sae


def avalia(sae):
    x, verdade = amostra(5000)
    rec, z = sae(x)
    erro = ((rec - x) ** 2).mean().item()
    esparsidade = (z > 1e-3).float().sum(dim=1).mean().item()
    # cada direcao verdadeira foi recuperada? maior |cosseno| com alguma coluna do decodificador
    cols = sae.dec.weight.detach()                       # (6, 12): uma coluna por unidade
    cols = cols / cols.norm(dim=0, keepdim=True)
    melhor = (direcoes @ cols).abs().max(dim=1).values   # (12 verdadeiras)
    return erro, esparsidade, melhor.mean().item()

for l1 in (0.0, 0.05):
    sae = treina(l1)
    erro, esp, corr = avalia(sae)
    print(f"L1 = {l1:4.2f} | erro de reconstrucao {erro:.4f} | unidades ativas por exemplo {esp:.1f} | "
          f"cosseno medio com a direcao verdadeira {corr:.2f}")
print("(a verdade tem ~0,5 feature ativas por exemplo: 12 x 4%)")
