from pyspark.sql import SparkSession
from pyspark.sql.functions import col, rand, floor, create_map, lit
from itertools import chain

spark = SparkSession.builder.master("local[*]").appName("Exercicio Consistente").getOrCreate()

df_nomes = spark.read.csv("D://Progamas//CompassUol//Sprint_6//Exercicios//secao-2_exercicio//parte_1_geracao-dados//nomes_aleatorios.txt")
df_nomes = df_nomes.toDF("Nomes")

paises_america_sul = [
    "Argentina", "Bolívia", "Brasil", "Chile", "Colômbia", "Equador", "Guiana",
    "Paraguai", "Peru", "Suriname", "Uruguai", "Venezuela", "Guiana Francesa"
]

ano_min = 1945
ano_max = 2010
intervalo = ano_max - ano_min + 1

# Cria a coluna rand uma única vez
df_nomes = df_nomes.withColumn("rand_base", rand())

# Mapa de países
mapa_paises = create_map(
    list(chain(*[(lit(i), lit(pais)) for i, pais in enumerate(paises_america_sul)]))
)

# Define país e ano a partir do mesmo rand_base
df_nomes = df_nomes.withColumn("pais_index", floor(col("rand_base") * len(paises_america_sul)))
df_nomes = df_nomes.withColumn("Pais", mapa_paises[col("pais_index")])
df_nomes = df_nomes.drop("pais_index")

df_nomes = df_nomes.withColumn(
    "AnoNascimento",
    floor(col("rand_base") * intervalo).cast("int") + ano_min
)

df_nomes = df_nomes.drop("rand_base")

# Filtra pessoas nascidas entre 1980 e 1994 
df_millennials = df_nomes.filter((col("AnoNascimento") >= 1980) & (col("AnoNascimento") <= 1994))

# Conta quantas pessoas pertencem à Geração Millennial
quantidade = df_millennials.count()

# Exibe o resultado
print(f"Número de pessoas da geração Millennials: {quantidade}")
