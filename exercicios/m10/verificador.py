"""Mini-verificador dos exercícios do módulo 10 (só biblioteca padrão)."""
import sys


def rodar(testes: list) -> None:
    """Roda cada função de teste e imprime [ok], [falta] ou [erro]."""
    passaram = 0
    for teste in testes:
        try:
            teste()
        except NotImplementedError:
            print(f"[falta] {teste.__name__}: ainda não implementado")
        except AssertionError as erro:
            print(f"[erro]  {teste.__name__}: {erro}")
        except Exception as erro:  # qualquer outro problema no seu código
            print(f"[erro]  {teste.__name__}: {type(erro).__name__}: {erro}")
        else:
            print(f"[ok]    {teste.__name__}")
            passaram += 1
    print(f"{passaram} de {len(testes)} testes passaram")
    sys.exit(0 if passaram == len(testes) else 1)


def aproximado(a: float, b: float, tol: float = 1e-6) -> bool:
    return abs(a - b) <= tol
