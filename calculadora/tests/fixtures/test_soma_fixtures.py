import pytest
from src.operacoes.soma import soma

# ==========================================
# 1. SOLUÇÃO BÁSICA (Abordagem Tradicional)
# O que era esperado na primeira etapa do exercício
# ==========================================

def test_soma_numeros_positivos():
    """Testa a soma de dois números inteiros positivos."""
    assert soma(2, 2) == 4

def test_soma_numeros_negativos():
    """Testa a soma de dois números inteiros negativos."""
    assert soma(-2, -3) == -5

def test_soma_numero_com_zero():
    """Testa a soma de um número positivo com zero."""
    assert soma(5, 0) == 5


# ==========================================
# 2. EXPLICAÇÃO: UTILIZAÇÃO DE FIXTURES
# Conceito: Injeção de dependência e preparação de massa de dados
# ==========================================

@pytest.fixture
def dados_para_soma():
    """
    Fixture que prepara e fornece os dados para o teste.
    Na vida real, poderia ser uma consulta a uma Base de Dados 
    ou a leitura de um ficheiro JSON.
    """
    return {
        "valor1": 10, 
        "valor2": 20, 
        "resultado_esperado": 30
    }

def test_soma_usando_fixture(dados_para_soma):
    """
    O Pytest percebe que o parâmetro tem o mesmo nome da fixture e 
    injeta o dicionário automaticamente aqui dentro.
    """
    resultado = soma(dados_para_soma["valor1"], dados_para_soma["valor2"])
    assert resultado == dados_para_soma["resultado_esperado"]


# ==========================================
# 3. EXPLICAÇÃO: DATA-DRIVEN TESTING (PARAMETRIZE)
# Conceito: Executar o mesmo teste várias vezes com dados diferentes
# ==========================================

@pytest.mark.parametrize("num1, num2, esperado", [
    (2, 2, 4),        # Cenário 1: Positivos
    (-2, -3, -5),     # Cenário 2: Negativos
    (5, 0, 5),        # Cenário 3: Soma com zero
    (-10, 20, 10),    # Cenário 4: Misto (negativo e positivo)
    (1.5, 2.5, 4.0),  # Cenário 5: Decimais (float)
    (100, -100, 0)    # Cenário 6: Valores opostos (anulação)
])
def test_soma_parametrizada(num1, num2, esperado):
    """
    Este ÚNICO teste vai ser executado 6 vezes de forma independente.
    Se o Cenário 2 falhar, o Pytest continuará a executar o Cenário 3.
    """
    assert soma(num1, num2) == esperado