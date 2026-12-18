import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from verificador import aproximado, rodar  # noqa: E402

from exercicios import Carteira, Conta, Posicao, SaldoInsuficiente


def teste_posicao():
    p = Posicao("PETR4", 100, 30.0)
    assert p.valor_de_custo == 3000.0
    assert p == Posicao("PETR4", 100, 30.0)


def teste_carteira():
    c = Carteira()
    c.adicionar("PETR4", 100, 30.0)
    c.adicionar("VALE3", 10, 60.0)
    c.adicionar("PETR4", 100, 40.0)
    assert c.tickers() == ["PETR4", "VALE3"]
    assert aproximado(c.posicoes["PETR4"].preco_medio, 35.0)
    assert aproximado(c.valor_de_custo(), 7000.0 + 600.0)


def teste_conta():
    conta = Conta(100.0)
    conta.depositar(50)
    conta.sacar(30)
    assert conta.saldo == 120.0
    assert conta.extrato == [("deposito", 50), ("saque", 30)]


def teste_conta_erros():
    conta = Conta(10.0)
    try:
        conta.sacar(20)
    except SaldoInsuficiente:
        assert conta.saldo == 10.0, "o saldo não pode mudar quando o saque falha"
    else:
        raise AssertionError("deveria levantar SaldoInsuficiente")
    try:
        conta.depositar(-5)
    except ValueError:
        pass
    else:
        raise AssertionError("deveria levantar ValueError")


rodar([teste_posicao, teste_carteira, teste_conta, teste_conta_erros])
