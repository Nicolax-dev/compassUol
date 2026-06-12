# Lista com 20 nomes de animais
animais = [
    "Cachorro", "Gato", "Leão", "Elefante", "Tigre",
    "Zebra", "Cavalo", "Rinoceronte", "Hipopótamo", "Urso",
    "Camelo", "Raposa", "Lobo", "Cervo", "Panda",
    "Tamanduá", "Anta", "Gavião", "Coruja", "Tartaruga"
]

# Ordenar em ordem alfabética
animais.sort()

# Imprimir um por um usando list comprehension
[print(animal) for animal in animais]

# Salvar em um arquivo de texto
with open("D:/Progamas/CompassUol/Sprint_6/Exercicios/secao-2_exercicio/parte_1_geracao-dados/animais.txt", "w", encoding="utf-8") as arquivo:
    
    for animal in animais:
        arquivo.write(animal + "\n")

