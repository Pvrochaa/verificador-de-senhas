import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import vazamentos
from vazamentos import contar_vazamentos, hash_sha1, separar_hash

# Hash real de "password": prefixo = "5BAA6", o resto é o sufixo.
SUFIXO_PASSWORD = "1E4C9B93F3F0682250B6CF8331B7EE68FD8"


def test_hash_sha1_password():
    assert hash_sha1("password") == "5BAA61E4C9B93F3F0682250B6CF8331B7EE68FD8"


def test_separar_hash_divide_em_prefixo_e_sufixo():
    prefixo, sufixo = separar_hash("5BAA61E4C9B93F3F0682250B6CF8331B7EE68FD8")
    assert prefixo == "5BAA6"
    assert sufixo == SUFIXO_PASSWORD


def test_senha_vazada_devolve_a_quantidade(monkeypatch):
    resposta_falsa = f"AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA:3\n{SUFIXO_PASSWORD}:42\n"
    monkeypatch.setattr(vazamentos, "buscar_sufixo", lambda prefixo: resposta_falsa)
    assert contar_vazamentos("password") == 42


def test_senha_nao_vazada_devolve_zero(monkeypatch):
    resposta_falsa = "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA:3\nBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB:7\n"
    monkeypatch.setattr(vazamentos, "buscar_sufixo", lambda prefixo: resposta_falsa)
    assert contar_vazamentos("password") == 0


def test_so_o_prefixo_e_enviado_pela_rede(monkeypatch):
    recebido = []

    def falsa(prefixo):
        recebido.append(prefixo)
        return ""

    monkeypatch.setattr(vazamentos, "buscar_sufixo", falsa)
    contar_vazamentos("password")
    assert recebido == ["5BAA6"]