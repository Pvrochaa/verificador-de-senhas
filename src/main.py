"""Verificador de senhas: roda no terminal."""

from getpass import getpass

from forca import analisar_senha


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


if __name__ == "__main__":
    main()
