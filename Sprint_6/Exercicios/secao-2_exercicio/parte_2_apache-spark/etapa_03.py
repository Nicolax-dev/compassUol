from pyspark.sql import SparkSession
from pyspark.sql.functions import col, rand, when


spark = SparkSession \
    .builder \
    .master("local[*]") \
    .appName("Exercicio Intro") \
    .getOrCreate()


df_nomes = spark.read.csv("D://Progamas//CompassUol//Sprint_6//Exercicios//secao-2_exercicio//parte_1_geracao-dados//nomes_aleatorios.txt")


df_nomes = df_nomes.toDF("Nomes")


df_nomes = df_nomes.withColumn("rand", rand())

# Mapeia valor aleatório para escolaridade
df_nomes = df_nomes.withColumn(
    "Escolaridade",
    when(col("rand") < 0.33, "Fundamental")
    .when(col("rand") < 0.66, "Medio")
    .otherwise("Superior")
)

# Remove a coluna auxiliar "rand"
df_nomes = df_nomes.drop("rand")

# Exibe resultado
df_nomes.show(10, truncate=False)
