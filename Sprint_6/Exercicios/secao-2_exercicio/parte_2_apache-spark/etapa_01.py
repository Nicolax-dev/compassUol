
from pyspark.sql import SparkSession
from pyspark import SparkContext, SQLContext

spark = SparkSession \
    .builder \
    .master ("local[*]") \
    .appName ("Exercicio Intro") \
    .getOrCreate()


df_nomes = spark.read.csv("D://Progamas//CompassUol//Sprint_6//Exercicios//secao-2_exercicio//parte_1_geracao-dados//nomes_aleatorios.txt")

df_nomes.show(5, truncate=False)




