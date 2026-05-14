import math

# Lê um número do teclado
numero = float(input("Digite um número: "))

# Calcula o fatorial (apenas para números inteiros não negativos)
if numero >= 0 and numero.is_integer():
    fatorial = math.factorial(int(numero))
else:
    fatorial = "Não definido (use inteiro não negativo)"

# Calcula a raiz quadrada
raiz = math.sqrt(numero) if numero >= 0 else "Não definida (número negativo)"

# Calcula o cosseno (em radianos)
cosseno = math.cos(numero)

# Mostra os resultados
print(f"Fatorial: {fatorial}")
print(f"Raiz quadrada: {raiz}")
print(f"Cosseno: {cosseno}")