"""Verificador de senhas: roda no terminal."""

from getpass import getpass

import requests

from forca import analisar_senha
from vazamentos import contar_vazamentos


def main() -> None:
    # getpass não mostra o que você digita, como em qualquer login sério.
    senha = getpass("Digite a senha para analisar (não aparece na tela): ")
    if not senha:
        print("Nenhuma senha informada.")
        return

    resultado = analisar_senha(senha)
    print(f"\nNota: {resultado['nota']}/100 - {resultado['classificacao']}")
    for dica in resultado["dicas"]:
        print(f"  - {dica}")

    print("\nVerificando vazamentos...")
    try:
        vezes = contar_vazamentos(senha)
    except requests.RequestException:
        print("Não foi possível checar agora (sem internet ou API fora do ar).")
        return

    if vezes:
        print(f"Essa senha apareceu {vezes:,} vezes em vazamentos. Não use!")
    else:
        print("Não encontrada em nenhum vazamento conhecido.")


if __name__ == "__main__":
    main()
