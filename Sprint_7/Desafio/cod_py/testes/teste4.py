# Criando as tabelas Fato e Dim

import os
from pyspark.sql import SparkSession, DataFrame
from pyspark.sql.functions import col, split, trim, array, when, explode, lower, lit, expr, coalesce, row_number
from pyspark.sql.window import Window


os.environ["HADOOP_HOME"] = r"C:\Hadoop"

spark = SparkSession.builder \
    .appName("ETL_Refined") \
    .getOrCreate()

# lendo os parquet original Trusted Zone
df_csv_original = spark.read.parquet("D://Progamas//CompassUol//Sprint_7//Desafio//data//trusted//part-csv.parquet")
df_json_original = spark.read.parquet("D://Progamas//CompassUol//Sprint_7//Desafio//data//trusted//part-json.parquet")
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
    df_base: DataFrame,          # DataFrame que vai receber o novo campo
    df_lookup: DataFrame,        # DataFrame que tem o campo a ser adicionado
    campo_chave_base: str,       # Nome da chave no df_base para o join
    campo_chave_lookup: str,     # Nome da chave no df_lookup para o join
    campo_lookup_adicionado: str,# Nome da coluna que será adicionada
    nome_final_campo: str = None # Nome final no DataFrame base (pode renomear)
) -> DataFrame:
    nome_final_campo = nome_final_campo

    if campo_chave_lookup == campo_chave_base:
        novo_nome = "df_1_id"
        df_base_temp = df_base.withColumnRenamed(campo_chave_base, novo_nome)
        chave_base_no_temp = novo_nome
    else:
        df_base_temp = df_base
        chave_base_no_temp = campo_chave_base

    # Agora você pode fazer o join usando os nomes corretos, por exemplo:

    df_joined = df_base_temp.join(
        df_lookup.select(campo_chave_lookup, campo_lookup_adicionado),
        df_base_temp[chave_base_no_temp] == df_lookup[campo_chave_lookup],
        how='left'
    )
    
    # Evita conflito de nomes duplicados (ex: id_filme)
    df_joined = df_joined.drop(df_lookup[campo_chave_lookup])
    
    # Renomeia o campo adicionado
    df_result = df_joined.withColumnRenamed(campo_lookup_adicionado, nome_final_campo)

    # Seleciona colunas da base original + campo adicionado
    colunas_base = df_base.columns
    df_result = df_result.select(*colunas_base, nome_final_campo)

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
    col("id_filme"), # string
    col("ano_lancamento").cast("int"),
    col("duracao").cast("int"),
    col("nota_media").cast("double"),
    col("numero_votos").cast("long"),
    col("genero_principal"),
    col("generos"),  # já é array
    col("personagem"),
    col("nome_artista"),
    col("ano_nascimento").cast("int"),
    col("ano_falecimento").cast("int")
)


df_json = df_json.select(
    col("id_filme"), # string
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

path_s3 = ("D://Progamas//CompassUol//Sprint_7//Desafio//data//refined") # obs -> esse é local

dim_generos.write.mode("overwrite").parquet(f"{path_s3}//Filmes//parquet//dim_generos")
dim_artistas.write.mode("overwrite").parquet(f"{path_s3}//Filmes//parquet//dim_artistas")
dim_diretores.write.mode("overwrite").parquet(f"{path_s3}//Filmes//parquet//dim_diretores")
dim_tempo.write.mode("overwrite").parquet(f"{path_s3}//Filmes//parquet//dim_tempo")
dim_pais_producao.write.mode("overwrite").parquet(f"{path_s3}//Filmes//parquet//dim_pais_producao")

fato_filme.write.mode("overwrite").parquet(f"{path_s3}//Filmes//parquet//fato_filme")


#----
# Visualiza o resultado
#----
dim_generos = dim_generos.drop_duplicates()
print(f"\n total da DIM_generos SEM duplicatas : {dim_generos.count()}")

print("Schema DIM_Generos")
dim_generos.printSchema()
dim_generos.show(dim_generos.count())

print("Schema DIM_Diretores")
dim_diretores.printSchema()
dim_diretores.show(dim_diretores.count())


print("Schema DIM_Pais_Producao")
dim_pais_producao.printSchema()
dim_pais_producao.show(dim_pais_producao.count())

print("Schema DIM_Artista")
dim_artistas.printSchema()
dim_artistas.show(dim_artistas.count())

print("Schema DIM_Tempo")
dim_tempo.printSchema()
dim_tempo.show(dim_tempo.count())


print("Schema Fato_Filmes")
fato_filme.printSchema()
fato_filme.show(10)










