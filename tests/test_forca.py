import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from forca import analisar_senha


def test_senha_comum_e_muito_fraca():
    resultado = analisar_senha("123456")
    assert resultado["nota"] == 0
    assert resultado["classificacao"] == "Muito fraca"


def test_senha_curta_pede_mais_caracteres():
    resultado = analisar_senha("Ab1!")
    assert "Use pelo menos 12 caracteres." in resultado["dicas"]


def test_caractere_repetido_e_penalizado():
    assert analisar_senha("aaaaaaaaaaaaaaaa")["nota"] < 40


def test_sequencia_e_penalizada():
    com_sequencia = analisar_senha("Abc123xyZ!Qw")["nota"]
    sem_sequencia = analisar_senha("Xk7#mP2$vL9!")["nota"]
    assert com_sequencia < sem_sequencia


def test_senha_longa_e_variada_e_muito_forte():
    resultado = analisar_senha("Xk7#mP2$vL9!qR4@")
    assert resultado["classificacao"] == "Muito forte"
    assert resultado["dicas"] == []
