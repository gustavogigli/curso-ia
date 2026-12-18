import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from verificador import aproximado, rodar  # noqa: E402

import numpy as np

from exercicios import beta_mqo, mqo_completo, r_quadrado, retornos_simples


def dados():
    rng = np.random.default_rng(7)
    n = 100
    x1, x2 = rng.normal(size=n), rng.normal(size=n)
    y = 1.0 + 2.0 * x1 - 0.5 * x2 + rng.normal(0, 0.5, size=n)
    return np.column_stack([np.ones(n), x1, x2]), y


def teste_retornos():
    r = retornos_simples([100, 110, 99])
    assert np.allclose(r, [0.10, -0.10]), r


def teste_beta_mqo():
    X, y = dados()
    ref = np.linalg.lstsq(X, y, rcond=None)[0]
    assert np.allclose(beta_mqo(X, y), ref)


def teste_r2():
    X, y = dados()
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    assert 0.8 < r_quadrado(y, X @ b) < 1.0
    assert aproximado(r_quadrado(y, y), 1.0)


def teste_mqo_completo():
    X, y = dados()
    beta, ep, t = mqo_completo(X, y)
    assert np.allclose(beta, np.linalg.lstsq(X, y, rcond=None)[0])
    assert ep.shape == (3,) and np.all(ep > 0)
    assert np.allclose(t, beta / ep)
    assert abs(t[1]) > 10, "x1 deveria ser muito significativo"


rodar([teste_retornos, teste_beta_mqo, teste_r2, teste_mqo_completo])
