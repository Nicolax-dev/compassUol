import random, time, os, names

random.seed(40)

qtd_nomes_unicos = 39080
qtd_nomes_aleatorios = 10000000

print(f"Gerando {qtd_nomes_unicos} nomes únicos...")
aux = set() # adicionei o SET para garantir a unicidade dos nomes
while len(aux) < qtd_nomes_unicos:
    aux.add(names.get_full_name())
aux = list(aux) 

print(f"Gerando {qtd_nomes_aleatorios} nomes aleatórios...")
dados = [random.choice(aux) for _ in range(qtd_nomes_aleatorios)]

# Salvar em um arquivo de texto
caminho = "D:/Progamas/CompassUol/Sprint_6/Exercicios/secao-2_exercicio/parte_1_geracao-dados/nomes_aleatorios.txt"
with open(caminho, "w", encoding="utf-8") as arquivo:
    for nome in dados:
        arquivo.write(nome + "\n")



