import math

class CalculadoraCientifica:
    def somar(self, a, b):
        return a + b

    def subtrair(self, a, b):
        return a - b

    def multiplicar(self, a, b):
        return a * b

    def dividir(self, a, b):
        if b == 0:
            raise ValueError("Divisão por zero não é permitida.")
        return a / b

    def potencia(self, a, b):
        return math.pow(a, b)

    def raiz(self, a):
        if a < 0:
            raise ValueError("Não existe raiz real de número negativo.")
        return math.sqrt(a)
