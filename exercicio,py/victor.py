# arquivo: validacao.py

def elaint(valor):
    """
    Recebe um valor e retorna inteiro.
    Se não for possível converter, gera exceção.
    """
    try:
        numero = int(valor)
        print(f"Valor inteiro: {numero}")
        return numero
    except ValueError:
        raise Exception("Erro: o valor informado não é um número inteiro.")


def elafloat(valor):
    """
    Recebe um valor e retorna float.
    Se não for possível converter, gera exceção.
    """
    try:
        numero = float(valor)
        print(f"Valor float: {numero}")
        return numero
    except ValueError:
        raise Exception("Erro: o valor informado não é um número float.")