# Verificador de Senhas

Ferramenta em Python que analisa a força de uma senha e dá dicas para melhorá-la.

> Projeto de estudo em Segurança da Informação, em construção.

## O que faz
- Dá uma nota de 0 a 100 considerando tamanho, variedade de caracteres, repetições e sequências óbvias.
- Reconhece senhas muito comuns (como `123456`).
- A senha é digitada sem aparecer na tela e nunca é gravada.

## Roadmap
- [x] Etapa 1: análise de força da senha
- [ ] Etapa 2: checar se a senha já apareceu em vazamentos (API HaveIBeenPwned, sem enviar a senha inteira)
- [ ] Etapa 3: gerador de senhas seguras

## Como rodar
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt

python src/main.py              # analisa uma senha
pytest                          # testes automatizados
```
