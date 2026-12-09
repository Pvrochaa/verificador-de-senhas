import string
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from gerador import TAMANHO_MINIMO, gerar_senha


def test_tamanho_padrao_e_16():
    assert len(gerar_senha()) == 16


def test_respeita_o_tamanho_pedido():
    assert len(gerar_senha(30)) == 30


def test_tem_os_quatro_tipos_de_caractere():
    # Repete várias vezes: a garantia vale para toda senha gerada, não só uma.
    for _ in range(50):
        senha = gerar_senha(TAMANHO_MINIMO)
        assert any(c in string.ascii_lowercase for c in senha)
        assert any(c in string.ascii_uppercase for c in senha)
        assert any(c in string.digits for c in senha)
        assert any(c in string.punctuation for c in senha)


def test_tamanho_abaixo_do_minimo_da_erro():
    with pytest.raises(ValueError):
        gerar_senha(TAMANHO_MINIMO - 1)


def test_senhas_geradas_sao_diferentes():
    assert len({gerar_senha() for _ in range(20)}) == 20
