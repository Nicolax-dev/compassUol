import random

# Gerar lista com 250 números inteiros aleatórios entre 0 e 1000
numeros = [random.randint(0, 1000) for _ in range(250)]

# Inverter a lista
numeros.reverse()

# Imprimir resultado
print(numeros)
