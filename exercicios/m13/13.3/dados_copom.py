"""13.3: gera um conjunto pequeno de exemplos (sintetico) para ajustar um modelo a classificar
trechos de comunicados do Copom e responder SEMPRE em JSON.
Rode: python dados_copom.py  -> cria copom_treino.jsonl e copom_teste.jsonl"""
import json
import random

random.seed(42)

# (trecho, rotulo) : os trechos são escritos por nos, no estilo de comunicados; não são citacoes reais
BASE = [
    ("O Comitê avalia que a inflação segue acima da meta e decidiu elevar a taxa Selic.", "restritivo"),
    ("Dado o risco de desancoragem das expectativas, o Comitê manteve postura vigilante e não descarta novas altas.", "restritivo"),
    ("A atividade econômica mostra aquecimento e o mercado de trabalho segue apertado, o que pressiona os preços de serviços.", "restritivo"),
    ("O Comitê interrompe o ciclo de alta e mantem a taxa Selic, acompanhando os próximos dados.", "neutro"),
    ("A taxa Selic permanece inalterada, e o Comitê reafirma que as decisoes dependem dos dados.", "neutro"),
    ("O cenário externo permanece incerto, com riscos em ambas as direções para a inflação.", "neutro"),
    ("A inflação recua de forma consistente e as expectativas convergem para a meta, o que permite reduzir a taxa Selic.", "expansionista"),
    ("Com a desaceleração da atividade, o Comitê iniciou o ciclo de cortes da taxa Selic.", "expansionista"),
    ("O Comitê avalia que há espaço para flexibilizar a política monetária nas próximas reunioes.", "expansionista"),
]
SUJEITOS = ["Em sua avaliação,", "Na reunião de hoje,", "Considerando o cenário,", "Em linhas gerais,", ""]


def exemplo(trecho, rotulo):
    prefixo = random.choice(SUJEITOS)
    texto = (prefixo + " " + trecho).strip()
    return {
        "prompt": [
            {"role": "system", "content": "Classifique o trecho de comunicado do Copom. Responda somente em JSON."},
            {"role": "user", "content": texto},
        ],
        "completion": [
            {"role": "assistant", "content": json.dumps({"postura": rotulo}, ensure_ascii=False)},
        ],
    }


def main():
    # teste = o ultimo trecho de cada postura (frases que o modelo nunca viu no treino)
    treino_base = [b for i, b in enumerate(BASE) if i % 3 != 2]
    teste_base = [b for i, b in enumerate(BASE) if i % 3 == 2]
    treino = [exemplo(t, r) for t, r in treino_base for _ in range(10)]
    teste = [exemplo(t, r) for t, r in teste_base for _ in range(3)]
    random.shuffle(treino)
    for nome, dados in (("copom_treino.jsonl", treino), ("copom_teste.jsonl", teste)):
        with open(nome, "w", encoding="utf-8") as f:
            for d in dados:
                f.write(json.dumps(d, ensure_ascii=False) + "\n")
        print(nome, len(dados), "exemplos")


if __name__ == "__main__":
    main()
