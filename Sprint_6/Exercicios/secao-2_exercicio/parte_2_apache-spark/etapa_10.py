from pyspark.sql import SparkSession
from pyspark.sql.functions import col, rand, floor, create_map, lit, when
from itertools import chain

spark = SparkSession.builder.master("local[*]").appName("Exercicio Intro").getOrCreate()

df_nomes = spark.read.csv("D://Progamas//CompassUol//Sprint_6//Exercicios//secao-2_exercicio//parte_1_geracao-dados//nomes_aleatorios.txt")
df_nomes = df_nomes.toDF("Nomes")

# Lista dos paises
paises_america_sul = [
"Argentina","Bolivia","Brasil","Chile","Colombia","Equador","Guiana",
"Paraguai","Peru","Suriname","Uruguai","Venezuela","Guiana Francesa"
]

ano_min = 1945
ano_max = 2010
intervalo = ano_max - ano_min + 1  # 66 anos

mapa_paises = create_map(
    list(chain(*[(lit(i), lit(pais)) for i, pais in enumerate(paises_america_sul)]))
)

df_nomes = df_nomes.withColumn("pais_index", floor(rand() * len(paises_america_sul)))
df_nomes = df_nomes.withColumn("Pais", mapa_paises[col("pais_index")])
df_nomes = df_nomes.drop("pais_index")

df_nomes = df_nomes.withColumn(
    "AnoNascimento",
    floor(rand() * intervalo).cast("int") + ano_min
)

# Criar coluna 'Geracao' com classificacões das geracões
df_nomes = df_nomes.withColumn(
    "Geracao",
    when((col("AnoNascimento") >= 1944) & (col("AnoNascimento") <= 1964), "Baby Boomers")
    .when((col("AnoNascimento") >= 1965) & (col("AnoNascimento") <= 1979), "Geracao X")
    .when((col("AnoNascimento") >= 1980) & (col("AnoNascimento") <= 1994), "Millennials (Geracao Y)")
    .when((col("AnoNascimento") >= 1995) & (col("AnoNascimento") <= 2015), "Geracao Z")
    .otherwise("Outra Geracao")
)

# Registrar view temporária para consulta SQL
df_nomes.createOrReplaceTempView("tabela_nomes")

# Consulta SQL para contar por pais e geracao
resultado = spark.sql("""
    SELECT Pais, Geracao, COUNT(*) AS Quantidade
    FROM tabela_nomes
    WHERE Geracao != 'Outra Geracao'
    GROUP BY Pais, Geracao
    ORDER BY Pais ASC, Geracao ASC
""")

# Mostrar o resultado
resultado.show(truncate=False)
