import re
import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim, lower, split, expr, when, array_contains
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, FloatType
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Jobjn


args = getResolvedOptions(sys.argv, ['JOB_NAME', 'entrada_csv','saida_parquet'])

# Contextos do Glue e Spark
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Caminhos
caminho_csv = "entrada_csv"
path_saida = args['saida_parquet']

# --------------------------
# SCHEMA 
# --------------------------
schema = StructType([
    StructField("id", StringType(), True),
    StructField("tituloPincipal", StringType(), True),
    StructField("tituloOriginal", StringType(), True),
    StructField("anoLancamento", IntegerType(), True),
    StructField("tempoMinutos", IntegerType(), True),
    StructField("genero", StringType(), True),
    StructField("notaMedia", FloatType(), True),
    StructField("numeroVotos", IntegerType(), True),
    StructField("generoArtista", StringType(), True),
    StructField("personagem", StringType(), True),
    StructField("nomeArtista", StringType(), True),
    StructField("anoNascimento", IntegerType(), True),
    StructField("anoFalecimento", IntegerType(), True),
    StructField("profissao", StringType(), True),
    StructField("titulosMaisConhecidos", StringType(), True),
])

# --------------------------
# LEITURA DO CSV
# --------------------------
df = spark.read.option("header", True) \
    .option("sep", ";") \
    .schema(schema) \
    .option("nullValue", "\\N") \
    .csv(caminho_csv)

# --------------------------
# FUNÇÕES AUXILIARES
# --------------------------
def to_snake_case(name):
    s1 = re.sub(r'(.)([A-Z][a-z]+)', r'\1_\2', name)
    s2 = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', s1)
    return s2.replace("__", "_").lower()

def renomear_colunas_para_snake_case(df):
    for old_name in df.columns:
        new_name = to_snake_case(old_name)
        if old_name != new_name:
            df = df.withColumnRenamed(old_name, new_name)
    return df

def padronizar_colunas_string(df):
    for field in df.schema.fields:
        if isinstance(field.dataType, StringType):
            nome = field.name
            df = df.withColumn(nome, when(trim(col(nome)) == "", None).otherwise(lower(trim(col(nome)))))
    return df

# --------------------------
# TRANSFORMAÇÕES
# --------------------------
df = renomear_colunas_para_snake_case(df)
df = padronizar_colunas_string(df)
df = df.withColumnRenamed("titulo_pincipal", "titulo_principal")

col_mult_valoradas = ["genero", "profissao", "titulos_mais_conhecidos"]
for col_name in col_mult_valoradas:
    array_col = f"{col_name}_array"
    df = df.withColumn(array_col, expr(f"transform(split({col_name}, ','), x -> trim(x))"))

df = df.withColumn("genero_principal",
    when(array_contains(col("genero_array"), "drama"), "drama")
    .when(array_contains(col("genero_array"), "romance"), "romance")
    .otherwise("outro")
)

df = df.withColumn("generos_secundarios", expr("filter(genero_array, x -> x != genero_principal)"))

# Conversões de tipos
colunas_int = ["ano_lancamento", "tempo_minutos", "numero_votos", "ano_nascimento", "ano_falecimento"]
for col_int in colunas_int:
    if col_int in df.columns:
        df = df.withColumn(col_int, col(col_int).cast(IntegerType()))

if "nota_media" in df.columns:
    df = df.withColumn("nota_media", col("nota_media").cast(FloatType()))

# --------------------------
# SALVAR COMO PARQUET
# --------------------------
df.coalesce(1).write.mode("overwrite").parquet(path_saida)

# Finaliza o job
job.commit()
