# impots para o Glue
import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

# impots para o meu cod
import os
from pyspark.sql import SparkSession, DataFrame
from pyspark.sql.functions import col, split, trim, array, when, explode, lower, lit, expr, coalesce, row_number
from pyspark.sql.window import Window
from datetime import datetime
from awsglue.dynamicframe import DynamicFrame



## @params: 
args = getResolvedOptions(sys.argv, ['JOB_NAME', "S3_INPUT_PATH_CSV", "S3_INPUT_PATH_JSON", "S3_OUTPUT_PATH", "GLUE_DATABASE"])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)

job.init(args['JOB_NAME'], args)

parquet_csv_original = args["S3_INPUT_PATH_CSV"]
parquet_json_original = args["S3_INPUT_PATH_JSON"]

# lendo os parquet original Trusted Zone
df_csv_original = spark.read.parquet(parquet_csv_original)
df_json_original = spark.read.parquet(parquet_json_original)
print("\n Schema assim que ler os Parquet Json e CSV")
df_csv_original.printSchema()
df_json_original.printSchema()


#-----
# normalizando colunas 
#----
df_csv_original = df_csv_original.withColumn(
    "titulo_original", lower(trim(col("titulo_original")))
)
df_json_original = df_json_original.withColumn(
    "titulo_csv", lower(trim(col("titulo_csv")))
)

# ------------------------
# Funções auxiliares
# ------------------------

def adicionar_campo_por_join(
    df_base: DataFrame,
    df_lookup: DataFrame,
    campo_chave_base: str,
    campo_chave_lookup: str,
    campo_lookup_adicionado: str,
    nome_final_campo: str = None
) -> DataFrame:
    nome_final_campo = nome_final_campo or campo_lookup_adicionado

    # Seleciona do df_lookup apenas as colunas necessárias, renomeando a chave para evitar ambiguidade
    df_lookup_sel = df_lookup.select(
        col(campo_chave_lookup).alias(f"{campo_chave_lookup}_lookup"),
        col(campo_lookup_adicionado)
    )

    # Faz o join usando o nome original da base e o nome renomeado do lookup
    df_joined = df_base.join(
        df_lookup_sel,
        df_base[campo_chave_base] == df_lookup_sel[f"{campo_chave_lookup}_lookup"],
        how='left'
    )

    # Remove a coluna renomeada do lookup, pois só foi usada para join
    df_joined = df_joined.drop(f"{campo_chave_lookup}_lookup")

    # Renomeia o campo adicionado, se necessário
    if campo_lookup_adicionado != nome_final_campo:
        df_joined = df_joined.withColumnRenamed(campo_lookup_adicionado, nome_final_campo)

    # Seleciona colunas da base original + o novo campo
    colunas_base = df_base.columns
    df_result = df_joined.select(*colunas_base, nome_final_campo)

    return df_result



def criar_dim_generos(df_csv: DataFrame, df_json: DataFrame) -> DataFrame:

    # Explode os gêneros (CSV)
    explod_genero_csv = df_csv.filter(col("generos").isNotNull()) \
        .select("id_filme", explode(col("generos")).alias("generos_csv")) \
        .filter(col("id_filme").isNotNull())
    
    # Explode os gêneros (JSON)
    explod_genero_json = df_json.filter(col("generos").isNotNull()) \
        .select("id_filme", explode(col("generos")).alias("generos_json")) \
        .filter(col("id_filme").isNotNull())
    
    print(f"\n Total de *explod_genero_csv* : {explod_genero_csv.count()} \n")
    print(f"\n Total de *explod_genero_json* : {explod_genero_json.count()} \n")

    # Une os dois dataframes explodidos
    dim_generos = explod_genero_csv.select("id_filme", col("generos_csv").alias("generos")) \
        .unionByName(
            explod_genero_json.select("id_filme", col("generos_json").alias("generos"))
        ) \
        .drop_duplicates(["id_filme", "generos"])


    print(f"\n Total da DIM_generos com duplicatas removidas: {dim_generos.count()}")

    # Adiciona coluna de gênero principal usando join
    dim_generos = adicionar_campo_por_join(
        dim_generos,
        df_csv,
        campo_chave_base='id_filme',
        campo_chave_lookup='id_filme',
        campo_lookup_adicionado='genero_principal',
        nome_final_campo='genero_principal'
    )

    return dim_generos


def criar_dim_tempo(df_json: DataFrame, df_csv: DataFrame) -> DataFrame:
    # --- Tempo com data completa (df_json) ---
    df_json_tempo = df_json.select("id_filme", "data_lancamento", "ano", "mes", "dia") \
        .withColumn("semestre", when(col("mes") <= 6, 1).otherwise(2)) \
        .withColumn("trimestre", 
                    when(col("mes") <= 3, 1)
                    .when(col("mes") <= 6, 2)
                    .when(col("mes") <= 9, 3)
                    .otherwise(4)) \
        .withColumn("flag_data_completa", lit(True))

    # --- Tempo com apenas ano (df_csv) ---
    df_csv_tempo = df_csv.select("id_filme", col("ano_lancamento").alias("ano")) \
        .withColumn("mes", lit(None).cast("integer")) \
        .withColumn("dia", lit(None).cast("integer")) \
        .withColumn("data_lancamento", lit(None).cast("date")) \
        .withColumn("semestre", lit(None).cast("integer")) \
        .withColumn("trimestre", lit(None).cast("integer")) \
        .withColumn("flag_data_completa", lit(False))

    # --- União ---
    dim_tempo = df_json_tempo.unionByName(df_csv_tempo).dropDuplicates(["id_filme", "data_lancamento"])

    # --- Cria id_tempo para datas completas (yyyymmdd) ou NULL para incompletas ---
    dim_tempo = dim_tempo.withColumn(
        "id_tempo",
        when(col("flag_data_completa"),
             expr("ano * 10000 + mes * 100 + dia"))
        .otherwise(lit(None))
    )

    # --- Reorganização das colunas ---
    
    dim_tempo = dim_tempo.select(
        "id_tempo", "id_filme", "data_lancamento", "flag_data_completa",
        "semestre", "trimestre", "ano", "mes", "dia"
    )

    return dim_tempo


#-----------
# add o campo id ao df_json
#----------
df_json_original = adicionar_campo_por_join(
    df_json_original,
    df_csv_original,
    campo_chave_base='titulo_csv', # origem na tb -> JSON
    campo_chave_lookup='titulo_original', # origem na tb -> CSV
    campo_lookup_adicionado='id',
    nome_final_campo='id_filme'
)

print("\n Schema apos add o caompo ID")
df_csv_original.printSchema()
df_json_original.printSchema()

df_csv_original.select("id", "titulo_original").show(5)
print(f"\n Quantidade de registro em **df_csv_original : {df_csv_original.select('id').count()}")

df_json_original.select("id_filme", "titulo_csv").show(5)
print(f"\n Quantidade de registro em **df_json_original : { df_json_original.select('id_filme').count()}")

df_json_original.filter(col("id_filme").isNull()).show(5)


#-------
# selecionado colunas que vou usar 
#--------
df_csv = df_csv_original.select(
"id", "ano_lancamento", "tempo_minutos", "nota_media", "numero_votos", "genero_principal", 
"genero_array", "personagem", "nome_artista", "ano_nascimento", "ano_falecimento"
 )
print("\n Schema e total delinhas apos Selecinar as colunas \n")
print("Schema CSV")
df_csv.printSchema()
total_linhas_csv = df_csv.count()
print(f"total de linhas CSV : {total_linhas_csv}")

df_json = df_json_original.select(
"id_filme","diretores", "titulo_csv", "paises_producao", "generos", 
"data_lancamento", "duracao", "nota_media", "votos", "ano", "mes", "dia", 
)
print("Schema JSON")
df_json.printSchema()
print(f"total de linhas JSON :  {df_json.count()}")


#-------
# Renomeando as colunas
#-------
df_csv = df_csv \
    .withColumnRenamed("id", "id_filme") \
    .withColumnRenamed("tempo_minutos", "duracao") \
    .withColumnRenamed("genero_array", "generos") \

df_json = df_json \
    .withColumnRenamed("titulo_csv", "titulo_filme") \
    .withColumnRenamed("paises_producao", "pais_producao") \
    .withColumnRenamed("votos", "numero_votos") \

print("\n Schema apos renomear as Colunas \n")
df_csv.printSchema()
df_json.printSchema()


#-----
# Definindo os tipos
#-----
df_csv = df_csv.select(
    col("id_filme"),
    col("ano_lancamento").cast("int"),
    col("duracao").cast("int"),
    col("nota_media").cast("double"),
    col("numero_votos").cast("long"),
    col("genero_principal"),
    col("generos"),
    col("personagem"),
    col("nome_artista"),
    col("ano_nascimento").cast("int"),
    col("ano_falecimento").cast("int")
)


df_json = df_json.select(
    col("id_filme"),
    col("diretores"),
    col("titulo_filme"),
    col("pais_producao"),
    col("generos"),
    col("data_lancamento"),
    col("duracao").cast("int"),
    col("nota_media").cast("double"),
    col("numero_votos").cast("long"),
    col("ano").cast("int"),
    col("mes").cast("int"),
    col("dia").cast("int")
)

print("\n Schema final: \n")
df_csv.printSchema()
df_json.printSchema()



# --- Converter string em array para diretores
df_json = df_json.withColumn(
    "diretores",
    when(
        (col("diretores").isNotNull()) & (trim(col("diretores")) != ""),
        split(col("diretores"), ",\\s*")
    ).otherwise(array())
)

# --- DIM DIRETORES
dim_diretores = df_json.select(
    explode("diretores").alias("nome_diretor"), "id_filme"
).drop_duplicates(["id_filme", "nome_diretor"])

# Criação de ID único por diretor
window_diretor = Window.orderBy("nome_diretor")
dim_diretores = dim_diretores.withColumn("id_diretor", row_number().over(window_diretor))


# --- DIM PAÍS DE PRODUÇÃO
dim_pais_producao = df_json.select(
    "id_filme", explode("pais_producao").alias("nome_pais")
).drop_duplicates(["id_filme", "nome_pais"])

window_pais = Window.orderBy("nome_pais")
dim_pais_producao = dim_pais_producao.withColumn("id_pais", row_number().over(window_pais))


# --- DIM ARTISTAS
dim_artistas = df_csv.select(
    "personagem", "nome_artista", "ano_nascimento", "ano_falecimento", "id_filme"
).drop_duplicates(["id_filme", "nome_artista", "personagem"])

window_artistas = Window.orderBy("nome_artista", "ano_nascimento", "personagem")
dim_artistas = dim_artistas.withColumn("id_artista", row_number().over(window_artistas))


# --- DIM GÊNEROS
dim_generos = criar_dim_generos(df_csv, df_json)


# --- DIM TEMPO
dim_tempo = criar_dim_tempo(df_json, df_csv)

# ==============================
# === CRIANDO A FATO FILME ===
# ==============================

# 1. Join CSV + JSON, priorizando dados do JSON
df_base = df_csv.alias("csv").join(
    df_json.alias("json"), on="id_filme", how="left"
).select(
    col("id_filme"),
    coalesce(col("json.duracao"), col("csv.duracao")).alias("duracao"),
    coalesce(col("json.nota_media"), col("csv.nota_media")).alias("nota_media"),
    coalesce(col("json.numero_votos"), col("csv.numero_votos")).alias("numero_votos"),
    col("nome_artista"),
    col("personagem")
)

# === JOIN com tempo
df_base = df_base.join(
    dim_tempo.select("id_filme", col("id_tempo").alias("fk_tempo")),
    on="id_filme", how="left"
)

# === JOIN com gênero
df_base = df_base.join(
    dim_generos.select("id_filme", col("genero_principal").alias("fk_genero_filme")),
    on="id_filme", how="left"
)

# === JOIN com artistas
df_base = df_base.join(
    dim_artistas.select("id_filme", "nome_artista", "personagem", "id_artista"),
    on=["id_filme", "nome_artista", "personagem"],
    how="left"
).drop("nome_artista", "personagem") \
 .withColumnRenamed("id_artista", "fk_artista")

# === JOIN com países
df_base = df_base.join(
    dim_pais_producao.select("id_filme", "nome_pais", "id_pais"),
    on="id_filme", how="left"
).drop("nome_pais") \
 .withColumnRenamed("id_pais", "fk_pais")

# === JOIN com diretores
df_base = df_base.join(
    dim_diretores.select("id_filme", "nome_diretor", "id_diretor"),
    on="id_filme", how="left"
).drop("nome_diretor") \
 .withColumnRenamed("id_diretor", "fk_diretor_filme")

# === SELEÇÃO FINAL
fato_filme = df_base.select(
    "id_filme",
    "fk_genero_filme",
    "fk_artista",
    "fk_pais",
    "fk_diretor_filme",
    "fk_tempo",
    "duracao",
    "nota_media",
    "numero_votos"
).dropDuplicates()


#---------
# Salvando em formato parquet
#--------

hoje = datetime.today()
ano = hoje.strftime("%Y")
mes = hoje.strftime("%m")
dia = hoje.strftime("%d")

output_base = args['S3_OUTPUT_PATH']
path_base = f"{output_base}"
database_glue = args['GLUE_DATABASE']

tabelas = {
    "dim_generos": dim_generos,
    "dim_artistas": dim_artistas,
    "dim_diretores": dim_diretores,
    "dim_tempo": dim_tempo,
    "dim_pais_producao": dim_pais_producao,
    "fato_filme": fato_filme
}

for nome, df in tabelas.items():
    path_completo = f"{path_base}/{nome}/{ano}/{mes}/{dia}"
    
    # Salva no S3 como Parquet
    df.coalesce(1) \
    .write \
    .mode("overwrite") \
    .parquet(path_completo)
    
    print(f"✅ Parquet salvo para {nome} em: {path_completo}")
    
    # Converte para DynamicFrame
    dyf = DynamicFrame.fromDF(df, glueContext, f"dyf_{nome}")

    # Registrar no Glue Catalog
    sink = glueContext.getSink(
        path=path_completo,
        connection_type="s3",
        updateBehavior="UPDATE_IN_DATABASE",
        partitionKeys=[],
        enableUpdateCatalog=True,
        transformation_ctx=f"datasink_{nome}"
    )
    sink.setCatalogInfo(
        catalogDatabase=database_glue,
        catalogTableName=nome
    )
    sink.setFormat("glueparquet")  # mesmo que parquet+snappy
    sink.writeFrame(dyf)
    
    print(f"🧠 Tabela {nome} registrada no Glue Catalog: {database_glue}.{nome}")

print("✅ ETL COMPLETO! Todas as tabelas foram processadas e registradas com sucesso.")


job.commit()

