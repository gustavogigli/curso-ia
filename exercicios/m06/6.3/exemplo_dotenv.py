"""6.3: lê uma chave de um arquivo .env com python-dotenv (use uma chave FALSA para testar)."""
import os

from dotenv import load_dotenv

load_dotenv()  # procura um arquivo .env na pasta atual e carrega as linhas NOME=valor

chave = os.environ.get("ANTHROPIC_API_KEY")

if chave is None:
    print("Nenhuma chave encontrada nem na variável de ambiente nem no .env")
else:
    print("chave encontrada; começa com", chave[:7], "e tem", len(chave), "caracteres")
