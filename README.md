# Verificador de Senhas

Ferramenta em Python que analisa a força de uma senha, checa se ela já vazou e gera senhas seguras.

> Projeto de estudo em Segurança da Informação.

## Demonstração

**Menu**

![Menu](imagens/menu.png)

**Verificando uma senha fraca**: nota 0 e milhões de vazamentos.

![Verificar](imagens/verificar.png)

**Gerando uma senha segura**

![Gerar](imagens/gerar.png)

**15 testes automatizados passando**

![Testes](imagens/testes.png)

## O que faz
- Dá uma nota de 0 a 100 considerando tamanho, variedade de caracteres, repetições e sequências óbvias.
- Reconhece senhas muito comuns (como `123456`).
- Consulta a API HaveIBeenPwned com k-anonimato: só 5 caracteres do hash SHA-1 saem do computador, nunca a senha.
- Gera senhas aleatórias com o módulo `secrets` (aleatoriedade criptográfica) e já analisa a senha gerada.
- A senha é digitada sem aparecer na tela e nunca é gravada.

## Roadmap
- [x] Etapa 1: análise de força da senha
- [x] Etapa 2: checar se a senha já apareceu em vazamentos (API HaveIBeenPwned, sem enviar a senha inteira)
- [x] Etapa 3: gerador de senhas seguras

## Como rodar
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt

python src/main.py              # menu: verificar ou gerar senha
pytest                          # testes automatizados
```
