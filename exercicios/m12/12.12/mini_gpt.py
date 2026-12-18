"""Mini-GPT em nivel de caractere, treinado nos romances de Machado de Assis.

Codigo proprio, no espirito das aulas de Andrej Karpathy ("Let's build GPT" e
nanoGPT). Uso:

    python mini_gpt.py --preset cpu-rapido
    python mini_gpt.py --preset colab
    python mini_gpt.py --gerar "Capitu" --carregar dados/gpt.pt
"""
import argparse
import math
import sys
import time
from pathlib import Path

import torch
import torch.nn as nn
import torch.nn.functional as F

from machado_dados import carregar

PRESETS = {
    # nome:        camadas, cabecas, n_embd, contexto, batch, passos, lr
    "cpu-rapido":   dict(n_layer=4, n_head=4, n_embd=128, bloco=128, batch=32, passos=1000, lr=3e-3),
    "cpu-notebook": dict(n_layer=4, n_head=4, n_embd=192, bloco=128, batch=32, passos=2000, lr=2e-3),
    "colab":        dict(n_layer=6, n_head=6, n_embd=384, bloco=256, batch=64, passos=5000, lr=1e-3),
}


class Atencao(nn.Module):
    """Self-attention causal com varias cabecas."""

    def __init__(self, n_embd, n_head, bloco, dropout):
        super().__init__()
        assert n_embd % n_head == 0
        self.n_head = n_head
        self.qkv = nn.Linear(n_embd, 3 * n_embd)   # Q, K e V de uma vez
        self.saida = nn.Linear(n_embd, n_embd)
        self.drop = nn.Dropout(dropout)
        mascara = torch.tril(torch.ones(bloco, bloco)).view(1, 1, bloco, bloco)
        self.register_buffer("mascara", mascara)

    def forward(self, x):
        B, T, C = x.shape
        q, k, v = self.qkv(x).split(C, dim=2)
        # (B, T, C) -> (B, n_head, T, C // n_head)
        q = q.view(B, T, self.n_head, -1).transpose(1, 2)
        k = k.view(B, T, self.n_head, -1).transpose(1, 2)
        v = v.view(B, T, self.n_head, -1).transpose(1, 2)
        d = q.size(-1)
        pontos = q @ k.transpose(-2, -1) / math.sqrt(d)          # (B, h, T, T)
        pontos = pontos.masked_fill(self.mascara[:, :, :T, :T] == 0, float("-inf"))
        pesos = self.drop(F.softmax(pontos, dim=-1))
        y = (pesos @ v).transpose(1, 2).contiguous().view(B, T, C)
        return self.saida(y)


class Bloco(nn.Module):
    def __init__(self, n_embd, n_head, bloco, dropout):
        super().__init__()
        self.ln1 = nn.LayerNorm(n_embd)
        self.att = Atencao(n_embd, n_head, bloco, dropout)
        self.ln2 = nn.LayerNorm(n_embd)
        self.mlp = nn.Sequential(
            nn.Linear(n_embd, 4 * n_embd), nn.GELU(),
            nn.Linear(4 * n_embd, n_embd), nn.Dropout(dropout))

    def forward(self, x):
        x = x + self.att(self.ln1(x))     # conexao residual
        x = x + self.mlp(self.ln2(x))
        return x


class MiniGPT(nn.Module):
    def __init__(self, vocab, n_layer, n_head, n_embd, bloco, dropout=0.1):
        super().__init__()
        self.bloco = bloco
        self.tok = nn.Embedding(vocab, n_embd)
        self.pos = nn.Embedding(bloco, n_embd)
        self.blocos = nn.Sequential(*[Bloco(n_embd, n_head, bloco, dropout)
                                      for _ in range(n_layer)])
        self.ln_final = nn.LayerNorm(n_embd)
        self.cabeca = nn.Linear(n_embd, vocab, bias=False)
        self.apply(self._init)

    @staticmethod
    def _init(m):
        if isinstance(m, nn.Linear):
            nn.init.normal_(m.weight, mean=0.0, std=0.02)
            if m.bias is not None:
                nn.init.zeros_(m.bias)
        elif isinstance(m, nn.Embedding):
            nn.init.normal_(m.weight, mean=0.0, std=0.02)

    def forward(self, idx, alvo=None):
        B, T = idx.shape
        x = self.tok(idx) + self.pos(torch.arange(T, device=idx.device))
        x = self.ln_final(self.blocos(x))
        logits = self.cabeca(x)                                  # (B, T, vocab)
        perda = None
        if alvo is not None:
            perda = F.cross_entropy(logits.view(-1, logits.size(-1)), alvo.view(-1))
        return logits, perda

    @torch.no_grad()
    def gerar(self, idx, n_novos, temperatura=0.8, top_k=40):
        for _ in range(n_novos):
            ctx = idx[:, -self.bloco:]
            logits, _ = self(ctx)
            logits = logits[:, -1, :] / temperatura
            if top_k:
                corte = torch.topk(logits, top_k).values[:, -1:]
                logits = logits.masked_fill(logits < corte, float("-inf"))
            prox = torch.multinomial(F.softmax(logits, dim=-1), 1)
            idx = torch.cat([idx, prox], dim=1)
        return idx


def preparar_dados(texto):
    """Vocabulario de caracteres (descarta simbolos raros) e divisao 90/10."""
    from collections import Counter
    cont = Counter(texto)
    simbolos = sorted(c for c, n in cont.items() if n >= 50)
    para_id = {c: i for i, c in enumerate(simbolos)}
    texto = "".join(c for c in texto if c in para_id)
    dados = torch.tensor([para_id[c] for c in texto], dtype=torch.long)
    corte = int(0.9 * len(dados))
    return simbolos, para_id, dados[:corte], dados[corte:]


def lote(dados, batch, bloco, device):
    ix = torch.randint(len(dados) - bloco - 1, (batch,))
    x = torch.stack([dados[i:i + bloco] for i in ix])
    y = torch.stack([dados[i + 1:i + bloco + 1] for i in ix])
    return x.to(device), y.to(device)


@torch.no_grad()
def estimar(modelo, treino, valid, cfg, device, n=10):
    modelo.eval()
    res = {}
    for nome, d in (("treino", treino), ("valid", valid)):
        soma = 0.0
        for _ in range(n):
            x, y = lote(d, cfg["batch"], cfg["bloco"], device)
            soma += modelo(x, y)[1].item()
        res[nome] = soma / n
    modelo.train()
    return res


def lr_no_passo(passo, cfg):
    aquecimento = max(1, cfg["passos"] // 20)
    if passo < aquecimento:
        return cfg["lr"] * (passo + 1) / aquecimento
    progresso = (passo - aquecimento) / max(1, cfg["passos"] - aquecimento)
    return cfg["lr"] * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * progresso)))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--preset", choices=PRESETS, default="cpu-rapido")
    p.add_argument("--passos", type=int)
    p.add_argument("--semente", type=int, default=1337)
    p.add_argument("--threads", type=int, help="threads da CPU (se o notebook estiver ocupado, tente 2)")
    p.add_argument("--salvar", default="dados/gpt.pt")
    p.add_argument("--carregar")
    p.add_argument("--gerar", default="\n", help="texto inicial da geracao")
    p.add_argument("--tamanho", type=int, default=600)
    p.add_argument("--temperatura", type=float, default=0.8)
    args = p.parse_args()

    sys.stdout.reconfigure(encoding="utf-8")        # acentos no console do Windows
    if args.threads:
        torch.set_num_threads(args.threads)
    cfg = dict(PRESETS[args.preset])
    if args.passos:
        cfg["passos"] = args.passos
    torch.manual_seed(args.semente)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"dispositivo: {device} | threads: {torch.get_num_threads()}")

    simbolos, para_id, treino, valid = preparar_dados(carregar())
    print(f"vocabulario: {len(simbolos)} simbolos | treino: {len(treino):,} | valid: {len(valid):,}")

    if args.carregar:
        ck = torch.load(args.carregar, map_location=device)
        cfg, simbolos = ck["cfg"], ck["simbolos"]
        para_id = {c: i for i, c in enumerate(simbolos)}
    modelo = MiniGPT(len(simbolos), cfg["n_layer"], cfg["n_head"],
                     cfg["n_embd"], cfg["bloco"]).to(device)
    n_par = sum(p.numel() for p in modelo.parameters())
    print(f"parametros: {n_par:,} ({n_par/1e6:.2f} M)")

    if args.carregar:
        modelo.load_state_dict(ck["modelo"])
    else:
        opt = torch.optim.AdamW(modelo.parameters(), lr=cfg["lr"],
                                betas=(0.9, 0.95), weight_decay=0.1)
        inicio = time.time()
        intervalo = max(1, cfg["passos"] // 6)
        for passo in range(cfg["passos"] + 1):
            if passo % intervalo == 0 or passo == cfg["passos"]:
                r = estimar(modelo, treino, valid, cfg, device)
                print(f"passo {passo:5d} | perda treino {r['treino']:.4f} | "
                      f"perda valid {r['valid']:.4f} | {time.time()-inicio:6.1f} s")
            if passo == cfg["passos"]:
                break
            for g in opt.param_groups:
                g["lr"] = lr_no_passo(passo, cfg)
            x, y = lote(treino, cfg["batch"], cfg["bloco"], device)
            _, perda = modelo(x, y)
            opt.zero_grad(set_to_none=True)
            perda.backward()
            torch.nn.utils.clip_grad_norm_(modelo.parameters(), 1.0)
            opt.step()
        print(f"tempo total de treino: {time.time()-inicio:.1f} s")
        Path(args.salvar).parent.mkdir(exist_ok=True)
        torch.save({"modelo": modelo.state_dict(), "cfg": cfg, "simbolos": simbolos}, args.salvar)

    modelo.eval()
    inicio_ids = [para_id[c] for c in args.gerar if c in para_id] or [para_id["\n"]]
    idx = torch.tensor([inicio_ids], device=device)
    saida = modelo.gerar(idx, args.tamanho, args.temperatura)[0].tolist()
    print("\n--- amostra gerada ---")
    print("".join(simbolos[i] for i in saida))


if __name__ == "__main__":
    main()
