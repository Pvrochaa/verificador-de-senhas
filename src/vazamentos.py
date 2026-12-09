"""Checa se uma senha já apareceu em vazamentos (API HaveIBeenPwned).

Usa k-anonimato: só os 5 primeiros caracteres do hash SHA-1 saem do computador. A senha em si nunca é enviada.
"""

import hashlib

import requests

URL_API = "https://api.pwnedpasswords.com/range/"


def hash_sha1(senha: str) -> str:
    """Devolve o hash SHA-1 da senha, em maiúsculas (formato da API)."""
    return hashlib.sha1(senha.encode("utf-8")).hexdigest().upper()


def separar_hash(hash_completo: str) -> tuple[str, str]:
    """Separa o hash em prefixo (5 primeiros caracteres) e sufixo (restante)."""
    return hash_completo[:5], hash_completo[5:]


def buscar_sufixo(prefixo: str) -> str:
    """Pergunta à API quais hashes começam com esse prefixo."""
    resposta = requests.get(URL_API + prefixo, timeout=10)
    resposta.raise_for_status()  # se der erro HTTP (404, 500...), levanta exceção
    return resposta.text


def contar_vazamentos(senha: str) -> int:
    """Quantas vezes a senha apareceu em vazamentos (0 = não encontrada)."""
    prefixo, sufixo = separar_hash(hash_sha1(senha))
    for linha in buscar_sufixo(prefixo).splitlines():
        sufixo_vazado, quantidade = linha.split(":")
        if sufixo_vazado == sufixo:
            return int(quantidade)
    return 0
