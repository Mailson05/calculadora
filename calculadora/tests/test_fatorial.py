import pytest
from src.operacoes.fatorial import fatorial

def test_fatorial_positivo():
    assert fatorial(5) == 120

def test_fatorial_zero():
    assert fatorial(0) == 1

def test_fatorial_maior_que_zero():
    assert fatorial(5) > 0

def test_fatorial_excecao_negativo():
    # Testa se a função levanta o erro correto ao receber um número negativo
    with pytest.raises(ValueError):
        fatorial(-1)