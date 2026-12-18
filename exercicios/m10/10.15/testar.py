import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from verificador import aproximado, rodar  # noqa: E402

import asyncio
import time

from exercicios import rodar_limitado, rodar_todas, somar_depois


def teste_somar_depois():
    inicio = time.perf_counter()
    assert asyncio.run(somar_depois(2, 3, 0.1)) == 5
    assert time.perf_counter() - inicio >= 0.09


def teste_rodar_todas():
    async def falha():
        raise ValueError("ruim")

    async def principal():
        return await rodar_todas([somar_depois(1, 1, 0.2), falha(), somar_depois(2, 2, 0.2)])

    inicio = time.perf_counter()
    r = asyncio.run(principal())
    duracao = time.perf_counter() - inicio
    assert r[0] == 2 and r[2] == 4 and isinstance(r[1], ValueError), r
    assert duracao < 0.35, f"não está em paralelo ({duracao:.2f}s)"


def teste_rodar_limitado():
    ativas = {"agora": 0, "pico": 0}

    async def tarefa(i):
        ativas["agora"] += 1
        ativas["pico"] = max(ativas["pico"], ativas["agora"])
        await asyncio.sleep(0.1)
        ativas["agora"] -= 1
        return i * i

    inicio = time.perf_counter()
    r = asyncio.run(rodar_limitado([lambda i=i: tarefa(i) for i in range(6)], 2))
    duracao = time.perf_counter() - inicio
    assert r == [0, 1, 4, 9, 16, 25], r
    assert ativas["pico"] == 2, f"pico de {ativas['pico']} simultâneas"
    assert 0.28 < duracao < 0.5, f"{duracao:.2f}s"


rodar([teste_somar_depois, teste_rodar_todas, teste_rodar_limitado])
