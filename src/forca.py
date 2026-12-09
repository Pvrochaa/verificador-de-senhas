"""Analisa a força de uma senha.

Ideia: dar pontos por características boas (tamanho, variedade) e
descontar pontos por características ruins (senha comum, repetições).
"""

import string

# Senhas que atacantes testam primeiro. Quem usa uma delas perde na hora.
SENHAS_COMUNS = {
    "123456", "12345678", "123456789", "password", "senha", "senha123",
    "qwerty", "abc123", "111111", "iloveyou", "admin", "letmein",
    "brasil", "flamengo", "corinthians", "minhasenha",
}


def analisar_senha(senha: str) -> dict:
    """Devolve a nota (0 a 100), a classificação e dicas de melhoria."""
    dicas = []

    # 1) Senha comum: nem adianta continuar a análise.
    if senha.lower() in SENHAS_COMUNS:
        return {
            "nota": 0,
            "classificacao": "Muito fraca",
            "dicas": ["Essa é uma das senhas mais usadas e testadas. Troque agora."],
        }

    nota = 0

    # 2) Tamanho: é o fator que mais pesa. Cada caractere dificulta o ataque.
    tamanho = len(senha)
    nota += min(tamanho, 16) * 3  # até 48 pontos
    if tamanho < 12:
        dicas.append("Use pelo menos 12 caracteres.")

    # 3) Variedade: quantos tipos de caractere aparecem.
    tem_minuscula = any(c in string.ascii_lowercase for c in senha)
    tem_maiuscula = any(c in string.ascii_uppercase for c in senha)
    tem_numero = any(c in string.digits for c in senha)
    tem_simbolo = any(c in string.punctuation for c in senha)

    tipos = sum([tem_minuscula, tem_maiuscula, tem_numero, tem_simbolo])
    nota += tipos * 10  # até 40 pontos
    if not (tem_maiuscula and tem_minuscula):
        dicas.append("Misture letras maiúsculas e minúsculas.")
    if not tem_numero:
        dicas.append("Adicione números.")
    if not tem_simbolo:
        dicas.append("Adicione símbolos (como ! @ # $).")

    # 4) Variedade de verdade: "aaaaaaaaaaaa" tem tamanho, mas é fraca.
    muito_repetida = tamanho > 0 and len(set(senha)) <= tamanho // 3
    if muito_repetida:
        dicas.append("Evite repetir os mesmos caracteres.")

    # 5) Sequências óbvias (abc, 123, qwe...).
    if _tem_sequencia(senha.lower()):
        nota -= 15
        dicas.append("Evite sequências como abc, 123 ou qwerty.")

    nota = max(0, min(100, nota + 12))  # +12 deixa uma senha ótima chegar a 100
    if muito_repetida:
        nota = min(nota, 25)  # repetir muito deixa a senha fraca, por maior que seja
    return {"nota": nota, "classificacao": _classificar(nota), "dicas": dicas}


def _tem_sequencia(senha: str) -> bool:
    """Procura 3 caracteres seguidos em ordem crescente ou no teclado."""
    teclado = "qwertyuiop asdfghjkl zxcvbnm"
    for i in range(len(senha) - 2):
        trio = senha[i : i + 3]
        a, b, c = (ord(x) for x in trio)
        if b - a == 1 and c - b == 1:  # abc, 123
            return True
        if trio in teclado:  # qwe, asd, zxc
            return True
    return False


def _classificar(nota: int) -> str:
    if nota < 30:
        return "Muito fraca"
    if nota < 50:
        return "Fraca"
    if nota < 70:
        return "Média"
    if nota < 90:
        return "Forte"
    return "Muito forte"
