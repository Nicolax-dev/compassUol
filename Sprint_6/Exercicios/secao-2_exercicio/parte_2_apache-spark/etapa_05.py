from pyspark.sql import SparkSession
from pyspark.sql.functions import col, rand, floor, create_map, lit
from itertools import chain

spark = SparkSession.builder.master("local[*]").appName("Exercicio Intro").getOrCreate()

df_nomes = spark.read.csv("D://Progamas//CompassUol//Sprint_6//Exercicios//secao-2_exercicio//parte_1_geracao-dados//nomes_aleatorios.txt")
df_nomes = df_nomes.toDF("Nomes")

# Lista dos países
paises_america_sul = [
    "Argentina",
    "Bolívia",
    "Brasil",
    "Chile",
    "Colômbia",
    "Equador",
    "Guiana",
    "Paraguai",
    "Peru",
    "Suriname",
    "Uruguai",
    "Venezuela",
    "Guiana Francesa"
]

ano_min = 1945
ano_max = 2010
intervalo = ano_max - ano_min + 1  # 66 anos

mapa_paises = create_map(
    list(chain(*[(lit(i), lit(pais)) for i, pais in enumerate(paises_america_sul)]))
)

# Gera índice aleatório entre 0 e len(lista)-1 para cada linha
df_nomes = df_nomes.withColumn("pais_index", floor(rand() * len(paises_america_sul)))

# Usa o mapa para buscar o país a partir do índice
df_nomes = df_nomes.withColumn("Pais", mapa_paises[col("pais_index")])

# Remove coluna auxiliar 'pais_index' se quiser
df_nomes = df_nomes.drop("pais_index")

df_nomes = df_nomes.withColumn(
    "AnoNascimento",
    floor(rand() * intervalo).cast("int") + ano_min
)
df_nomes.show(10, truncate=False)
