import json            # biblioteca padrão (já vem com o Python)
import math

import calculos          # módulo seu, na mesma pasta
from calculos import valor_futuro as vf

print(round(calculos.juro_real(15.0, 5.35), 2))
print(round(vf(1000, 0.01, 12), 2))
print(math.sqrt(144), json.dumps({"ok": True}))
