"""Gera senhas aleatórias seguras.

Usa o módulo `secrets` (aleatoriedade criptográfica), nunca `random`:
o `random` é previsível e não serve para segurança.
"""

import secrets
import string

TAMANHO_MINIMO = 8
SIMBOLOS = "!@#$%&*-_?+="  # só os mais comuns, aceitos pela maioria dos sites


def gerar_senha(tamanho: int = 16) -> str:
    """Gera uma senha com letras maiúsculas, minúsculas, números e símbolos."""
    if tamanho < TAMANHO_MINIMO:
        raise ValueError(f"O tamanho mínimo é {TAMANHO_MINIMO} caracteres.")

    grupos = [
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        SIMBOLOS,
    ]
    # Letras entram repetidas no "saco" para aparecerem bem mais que números
    # e símbolos: a senha fica mais legível e continua forte pelo tamanho.
    todos = string.ascii_lowercase * 3 + string.ascii_uppercase * 2 + string.digits + SIMBOLOS

    # Garante pelo menos 1 caractere de cada grupo...
    senha = [secrets.choice(grupo) for grupo in grupos]
    # ...e completa o resto com qualquer caractere.
    senha += [secrets.choice(todos) for _ in range(tamanho - len(grupos))]

    # Embaralha para os 4 primeiros não ficarem sempre na mesma ordem.
    secrets.SystemRandom().shuffle(senha)
    return "".join(senha)
