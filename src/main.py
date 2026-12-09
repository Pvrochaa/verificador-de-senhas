"""Verificador de senhas: roda no terminal."""

from getpass import getpass

import requests

from forca import analisar_senha
from gerador import TAMANHO_MINIMO, gerar_senha
from vazamentos import contar_vazamentos


def mostrar_analise(senha: str) -> None:
    """Mostra a nota, as dicas e se a senha já apareceu em vazamentos."""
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


def verificar() -> None:
    # getpass não mostra o que você digita, como em qualquer login sério.
    senha = getpass("Digite a senha para analisar (não aparece na tela): ")
    if not senha:
        print("Nenhuma senha informada.")
        return
    mostrar_analise(senha)


def gerar() -> None:
    texto = input(f"Tamanho da senha (mínimo {TAMANHO_MINIMO}, padrão 16): ").strip()
    try:
        tamanho = int(texto) if texto else 16
        senha = gerar_senha(tamanho)
    except ValueError:
        print(f"Tamanho inválido. Use um número inteiro a partir de {TAMANHO_MINIMO}.")
        return

    print(f"\nSenha gerada: {senha}")
    mostrar_analise(senha)
    print("\nGuarde a senha em um gerenciador de senhas. Ela não é salva em lugar nenhum.")


def main() -> None:
    print("1) Verificar uma senha")
    print("2) Gerar uma senha")
    opcao = input("Escolha: ").strip()

    if opcao == "1":
        verificar()
    elif opcao == "2":
        gerar()
    else:
        print("Opção inválida.")


if __name__ == "__main__":
    main()
