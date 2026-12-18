"""Exercícios do capítulo 10.15. Complete as funções e rode: python testar.py"""
import asyncio


async def somar_depois(a, b, espera):
    """Básico: espera `espera` segundos (asyncio.sleep) e devolve a + b."""
    raise NotImplementedError("complete aqui")


async def rodar_todas(corrotinas):
    """Intermediário: roda a lista de corrotinas ao mesmo tempo e devolve os resultados
    na mesma ordem. Se uma falhar, devolva o objeto da exceção naquele lugar (sem derrubar as outras)."""
    raise NotImplementedError("complete aqui")


async def rodar_limitado(fabricas, simultaneas):
    """Desafio: `fabricas` é uma lista de funções SEM argumentos que criam uma corrotina quando
    chamadas. Rode todas, mas com no máximo `simultaneas` ao mesmo tempo (Semaphore).
    Devolva os resultados na ordem."""
    raise NotImplementedError("complete aqui")
