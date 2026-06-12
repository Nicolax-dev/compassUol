import sys
import re
from datetime import datetime
from awsglue.context import GlueContext
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from pyspark.sql.functions import col, lower, trim, to_date, year, month, dayofmonth, split, when, array, lit

# GlueContext e SparkContext
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

# Função para converter nomes para snake_case
def to_snake_case(name):
    s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
    s2 = re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1)
    return s2.replace("__", "_").lower()

# Parâmetros de entrada (pode receber via Glue Job args ou deixar fixo)
args = getResolvedOptions(sys.argv, ['S3_INPUT_PATH', 'S3_OUTPUT_PATH'])

input_path = args['S3_INPUT_PATH'] 
output_path = args['S3_OUTPUT_PATH']  

# Lê JSON do S3
df = spark.read.option("multiline", True).json(input_path)

print("\n JSON lido \n")
df.printSchema()
print(f"Total de registros iniciais: {df.count()}")

# Renomear colunas para snake_case
for old_name in df.columns:
    df = df.withColumnRenamed(old_name, to_snake_case(old_name))

print("\n Colunas Regularisadas \n")
df.printSchema()
df.show(5)

# Limpeza dos dados
df = df.dropna(subset=["titulo_tmdb", "generos", "data_lancamento"])
df = df.withColumn("data_lancamento", to_date("data_lancamento", "yyyy-MM-dd"))
df = df.withColumn("ano", year("data_lancamento"))
df = df.withColumn("mes", month("data_lancamento"))
df = df.withColumn("dia", dayofmonth("data_lancamento"))

colunas_texto = [
    "generos", "idioma_original", "idiomas_falados", "status",
    "titulo_tmdb", "titulo_original", "tagline"
]
for col_name in colunas_texto:
    df = df.withColumn(col_name, lower(trim(col(col_name))))

df = df.filter((col("nota_media") >= 0) & (col("nota_media") <= 10))
df = df.dropDuplicates(["id_tmdb", "titulo_tmdb"])

print(f"Total de registros após limpeza: {df.count()}")

colunas_array = [
    "generos",
    "idiomas_falados",
    "elenco_principal",
    "paises_producao",
    "palavras_chave"
]

# Converte cada uma para array, caso não esteja vazia
for coluna in colunas_array:
    df = df.withColumn(
        coluna,
        when(
            (col(coluna).isNotNull()) & (trim(col(coluna)) != ""),
            split(col(coluna), ",\\s*")
        ).otherwise(array())
    )

# 12 Cria o caminho final com data dinâmica 
hoje = datetime.today()
ano = hoje.strftime("%Y")
mes = hoje.strftime("%m")
dia = hoje.strftime("%d")


path_saida = f"{output_path}/{ano}/{mes}/{dia}/"

# Gravar em Parquet particionado
df.coalesce(1) \
    .write \
    .mode("overwrite") \
    .parquet(path_saida)
    
print("\n Schema e Colunas Final \n")
df.printSchema()
df.show(5)

print(f"\nArquivo gravado em: {path_saida}")
print("Processo finalizado.")