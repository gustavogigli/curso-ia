# Capítulo 10.15: asyncio básico. Rode com: python async_basico.py
import asyncio
import time


async def consultar_serie(codigo: int, espera: float) -> str:
    """Simula uma chamada de rede: `await asyncio.sleep` cede a vez para outras tarefas."""
    await asyncio.sleep(espera)
    return f"série {codigo} ok"


async def em_fila() -> None:
    inicio = time.perf_counter()
    for codigo in (432, 433, 1):
        print(await consultar_serie(codigo, 0.5))
    print(f"em fila: {time.perf_counter() - inicio:.1f}s")


async def em_paralelo() -> None:
    inicio = time.perf_counter()
    resultados = await asyncio.gather(
        consultar_serie(432, 0.5),
        consultar_serie(433, 0.5),
        consultar_serie(1, 0.5),
    )
    print(resultados)
    print(f"em paralelo: {time.perf_counter() - inicio:.1f}s")


async def com_taskgroup() -> None:
    async with asyncio.TaskGroup() as grupo:
        t1 = grupo.create_task(consultar_serie(432, 0.2))
        t2 = grupo.create_task(consultar_serie(433, 0.3))
    print("TaskGroup:", t1.result(), "|", t2.result())


async def falha(codigo: int) -> str:
    await asyncio.sleep(0.1)
    if codigo == 999:
        raise ValueError("série inexistente")
    return f"série {codigo} ok"


async def tratando_erros() -> None:
    resultados = await asyncio.gather(falha(432), falha(999), falha(433), return_exceptions=True)
    for r in resultados:
        print("  ", "ERRO:" if isinstance(r, Exception) else "ok:", r)


async def limitando_simultaneas() -> None:
    limite = asyncio.Semaphore(3)            # no máximo 3 ao mesmo tempo
    ativas = 0
    pico = 0

    async def uma(i: int) -> None:
        nonlocal ativas, pico
        async with limite:
            ativas += 1
            pico = max(pico, ativas)
            await asyncio.sleep(0.1)
            ativas -= 1

    inicio = time.perf_counter()
    await asyncio.gather(*(uma(i) for i in range(9)))
    print(f"9 tarefas, pico de {pico} simultâneas, {time.perf_counter() - inicio:.1f}s")


def bloqueante(n: int) -> int:
    time.sleep(0.3)                           # código comum, que trava a thread
    return n * 2


async def com_thread() -> None:
    inicio = time.perf_counter()
    r = await asyncio.gather(*(asyncio.to_thread(bloqueante, n) for n in range(5)))
    print(r, f"{time.perf_counter() - inicio:.1f}s (5 chamadas de 0,3s)")


async def com_timeout() -> None:
    try:
        async with asyncio.timeout(0.2):
            await consultar_serie(432, 5)
    except TimeoutError:
        print("estourou o tempo limite")


async def principal() -> None:
    await em_fila()
    await em_paralelo()
    await com_taskgroup()
    await tratando_erros()
    await limitando_simultaneas()
    await com_thread()
    await com_timeout()


asyncio.run(principal())

# O erro clássico: chamar sem await
coroutine = consultar_serie(432, 0)
print(type(coroutine).__name__)
coroutine.close()          # fecha para o Python não reclamar
