class Divisao:
    """
    Classe para realizar a operação de divisão.
    """
    def dividir(self, a, b):
        """
        Divide a por b.
        """
        if b == 0:
            raise ValueError("Divisão por zero não é permitida.")
        return a / b
