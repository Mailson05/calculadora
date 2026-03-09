def fatorial(n):
    """
    Calcula o fatorial de um número inteiro não negativo.
    """
    if n < 0:
        raise ValueError("Fatorial não é definido para números negativos.")
    if n == 0:
        return 1
    else:
        return n * fatorial(n - 1)