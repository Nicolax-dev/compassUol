<a id="desafio-pratico"></a>
## 🚀 Desafio Prático
> [**Voltar ao Resumo ⬅️**](../README.md)

### 🎯 Objetivo

1. **Modelagem de Dados - Camada Refined**
   - Modelar os dados com foco em **modelagem multidimensional** e na **1ª Forma Normal (FN1)**, a fim de permitir consultas sob diferentes perspectivas.

2. **Processamento - Camada Refined**
   - Criar a camada *Refined* com base nos dados da *Trusted Zone*.

   - Criar tabelas no **AWS Glue Data Catalog**, a fim de disponibilizar os dados para ferramentas de visualização como o **Amazon QuickSight**, com origem nos dados tratados da *Trusted*.

   - Utilizar **Apache Spark** e *jobs* para transformar os dados no formato **Parquet**, particionando quando necessário, de acordo com os requisitos definidos para a camada de visualização.

---

<br>




### Perguntas Elaboradas para o Desafio

🎥 **Sobre os Filmes**
- Existe alguma correlação entre tempo de duração e nota média?
- Quantos gêneros distintos um filme pode ter? Há algum padrão?

👤 **Sobre os Artistas**
- Quais artistas participaram de mais filmes com notas médias elevadas?
- Há alguma relação entre o ano de nascimento do artista e os papéis desempenhados?
- Quais artistas participaram dos filmes mais populares (maior número de votos)?
- Quantos artistas faleceram no mesmo ano do lançamento do filme?

🌍 **Análises por país, idioma e certificações**
- Quantos filmes foram produzidos nos EUA e quantos na Índia?

👥 **Informações sobre elencos e diretores**
- Quais diretores dirigiram mais de um filme na base ?

---



## 📚 Índice

- [🚀 Desafio](#desafio-pratico)
- [📁 Entregáveis](#entregaveis-do-desafio)
- [⚙️ Tecnologias Utilizadas](#tecnologias-utilizadas)
- [🧩 Etapas do Desafio](#etapas-do-desafio)
  - [📌 Etapa 1 — Mdelagem dos Dados](#etapa-1-modelagem-dados)
  - [📌 Etapa 2 — Criar Jobs no AWS Glue](#etapa-2-criando-job)
  - [📌 Etapa 3 - Criando o codigo](#etapa-3-cod-job)
- [✅ Conclusão](#conclusao)


---



<a id="entregaveis"></a>

### 📁 Entregáveis do Desafio 

| Arquivo/Item                                                         |
|----------------------------------------------------------------------|
| `docs/` (código, comentários e demais artefatos desenvolvidos)       |
| `.md` (evidências e documentação)                                    |
| `imgs/` (imagens das execuções e resultados)                         |
| `codigo desenvolvido para o job, 1 .py`                        |

| Arquivos extras que eu criei                     |
|--------------------------------------------------|
| `cod_python/` (arquivos auxiliares do desafio)   |
| `data/`   (pasta para armazenar dados)           |

---


<a id="tecnologias-utilizadas"></a>
### ⚙️ Tecnologias Utilizadas

- Python
- Spark
- AWS IAM
- AWS Glue
- AWS Data Catalog
- AWS Athena
- AWS CloudWatch
- S3

---

### 📂 Estrutura do bucket na AWS S3:

```
Bucket/
├── Layers/
├── Prossed/
├── Raw/
├── Refined/
├── Trusted/
```

🛑Observações:


-   `Raw/` ➡ pasta que armazena os CSV que esportei inicialmente(Filmes e Series)
-   `Layers/` ➡ pasta que armazena a `layer que criei` para AWS Lambda
-   `Processed/` ➡ pasta que armazena o `CSV que gerei` com os filmes selecionados.
-   `Trusted/` ➡ pasta que armazena os parquet gerados, apartir do CSV e JSON.
-   `Refined ` ➡ pasta que os dados estão prontos para análise e extração de insights.

---

<a id="etapa-1-modelagem-dados"></a>

## 📌 Etapa 1 —  Modelagem dos Dados  

Para criar a modelagem analize as tabelas CSV e JSON no AWS Data Catalog

#### Estrutura das Tabelas no Data  Catalog

1. **`CSV`**
    -   id                                `string`
    -   titulo_principal                  `string`
    -   titulo_original                   `string`
    -   ano_lancamento                    `int`
    -   tempo_minutos                     `int`
    -   genero                            `string`
    -   nota_media                        `float`
    -   numero_votos                      `int`
    -   genero_artista                    `string`
    -   personagem                        `string`
    -   nome_artista                      `string`
    -   ano_nascimento                    `int`
    -   ano_falecimento                   `int`
    -   profissao                         `string`
    -   titulos_mais_conhecidos           `string`
    -   genero_array                      `array`
    -   profissao_array                   `array`
    -   titulos_mais_conhecidos_array     `array`
    -   genero_principal                  `string`
    -   generos_secundarios               `array`


2. **`JSON`**
    -   certificacao_br                    `string`
    -   certificacao_us                    `string`
    -   data_lancamento                    `date`
    -   diretores                          `string`
    -   duracao                            `bigint`
    -   elenco_principal                   `array`
    -   generos                            `array`
    -   homepage                           `string`
    -   id_im_db                           `string`
    -   id_tmdb                            `bigint`
    -   idioma_original                    `string`
    -   idiomas_falados                    `array`
    -   nota_media                         `double`
    -   orcamento                          `bigint`
    -   paises_producao                    `array`
    -   palavras_chave                     `array`
    -   popularidade                       `double`
    -   poster_url                         `string`
    -   produtoras                         `string`
    -   receita                            `bigint`
    -   sinopse                            `string`
    -   status                             `string`
    -   tagline                            `string`
    -   titulo_csv                         `string`
    -   titulo_original                    `string`
    -   titulo_tmdb                        `string`
    -   votos                              `bigint`
    -   ano                                `int`
    -   mes                                `int`
    -   dia                                `int`


    ---
    <br>



### Após isso selecione os dados que vai utilizar

1. **`CSV`*** :    
    -   id                                `string`
    -   ano_lancamento                    `int` 
    -   tempo_minutos                     `int`
    -   nota_media                        `float`
    -   numero_votos                      `int`
    -   genero_principal                  `string`
    -   genero_array                      `array` 
    -   personagem                        `string`
    -   nome_artista                      `string`
    -   ano_nascimento                    `int`
    -   ano_falecimento                   `int`


2. **`JSON`** :
    -   diretores                           `string` 
    -   titulo_csv                         `string`
    -   paises_producao                    `array` 
    -   generos                            `array` 
    -   data_lancamento                    `date`
    -   duracao                            `bigint` 
    -   nota_media                         `double`
    -   votos                              `bigint`
    -   ano                                `int`
    -   mes                                `int`
    -   dia                                `int`





### E no final monte um DER (Diagrama Entidade Relacionamento)

![img_der](../Evidencias/desafio/der/der.png)

-   ---
<br><br><br><br>




<a id="etapa-2-criando-job"></a>

## 📌 Etapa 2 —  Criando o JOB  

#### Para criar o JOB execute os mesmos passos da sprint 06.
-   👉 [`Clique aqui para acessar a Sprint 06`](../../Sprint_6/Desafio/README.md)

<br>

#### Configurar Script do Job

Agora temos que configurar o job para gastar o mínimo possível.

Com a tela do script aberta, procure por:
- `Job details`

Após isso, abrirá a tela para as configurações. Em **Basic properties**, configure:

**Nome do script**:
- `Nome`

**IAM Role**:
- `Crie uma com as permissões necessárias ou use uma já criada.` 

**Type**:
- `Spark`

**Glue Version**:
- `Glue 3.0 - Supports Spark 3.1, Scala 3, Python 3`

**Language**:
- `Python`

**Worker type**:
- `G1x`

**Requested number of workers**:
- `2`

**Job bookmark**:
- `Disable`  

**Number of retries**:
- `0`

**Job timeout (minutes)**:
- `60`

> (Demais opções permanecem iguais) 


**Agora, em `Advanced properties`**:

**Script filename**:  
- nome do seu script.

**Spark UI**:  
- Desmarque a opção.

> (Demais opções permanecem iguais)

---

**Agora clique em `Save`**.

> Pronto! Seu job está criado, com as configurações setadas e salvo. Por fim, basta colar o script na primeira parte, em: `Script`, agora clique em **Save**.  Desta forma seu job está completo, basta rodar clicando em: `RUN`  

<br><br><br><br>



---


<a id="etapa-3-cod-job"></a>

## 📌 Etapa 3 —  Criando o Codigo para JOB  

Por fim criar o codigo para o JOB.

`OBS` : Lembre-se de sempre testar localmente para evitar gastos

### Imports 

```python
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
```

---
<br>

### Carregando os parametros
```python
args = getResolvedOptions(sys.argv, ['JOB_NAME', "S3_INPUT_PATH_CSV", "S3_INPUT_PATH_JSON", "S3_OUTPUT_PATH", "GLUE_DATABASE"])
```

---
<br>


### Normalizando colunas
```python
#-----
# normalizando colunas 
#----
df_csv_original = df_csv_original.withColumn(
    "titulo_original", lower(trim(col("titulo_original")))
)
df_json_original = df_json_original.withColumn(
    "titulo_csv", lower(trim(col("titulo_csv")))
)
```

---
<br>



### Funções auxiliares
<br>

####  ADD campo por join
```python
def adicionar_campo_por_join(
    df_base: DataFrame,          # DataFrame que vai receber o novo campo
    df_lookup: DataFrame,        # DataFrame que tem o campo a ser adicionado
    campo_chave_base: str,       # Nome da chave no df_base para o join
    campo_chave_lookup: str,     # Nome da chave no df_lookup para o join
    campo_lookup_adicionado: str,# Nome da coluna que será adicionada
    nome_final_campo: str = None # Nome final no DataFrame base (pode renomear)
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
```

---
<br>

#### Criar a DIM_Generos
```python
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
```

---
<br>



#### Criar Dim_Tempo
```python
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
```

#### 🧠 Lógica de Criação do Campo `id_tempo`

Durante o processamento da dimensão `dim_tempo`, foi criado o campo `id_tempo` com o objetivo de gerar um identificador único para cada data completa no formato `yyyymmdd`. Esse identificador facilita o relacionamento com tabelas fato no modelo dimensional.

A criação segue a seguinte lógica:

- Se a data for **completa** (ou seja, contém **ano**, **mês** e **dia** válidos), o campo `id_tempo` é calculado com a expressão: ano * 10000 + mes * 100 + dia

Isso gera valores no formato `yyyymmdd` (por exemplo, 20250713).

- Se a data estiver **incompleta** (faltando algum dos componentes), o valor de `id_tempo` é definido como `NULL`, evitando registros ambíguos na dimensão tempo.

Esse tratamento garante integridade na chave temporal e compatibilidade com joins otimizados em tabelas fato, além de possibilitar filtragens eficientes por tempo.


---
<br>

### Selecionando, Renomeando E definindo os Tipos 
```python

#-------
# selecionado colunas que vou usar 
#--------
df_csv = df_csv_original.select(
"id", "ano_lancamento", "tempo_minutos", "nota_media", "numero_votos", "genero_principal", 
"genero_array", "personagem", "nome_artista", "ano_nascimento", "ano_falecimento"
 )

df_json = df_json_original.select(
"id_filme","diretores", "titulo_csv", "paises_producao", "generos", 
"data_lancamento", "duracao", "nota_media", "votos", "ano", "mes", "dia", 
)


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
```

---
<br>

### Tratando coluna Diretores
```python
# --- Converter string em array para diretores
df_json = df_json.withColumn(
    "diretores",
    when(
        (col("diretores").isNotNull()) & (trim(col("diretores")) != ""),
        split(col("diretores"), ",\\s*")
    ).otherwise(array())
)
```

-   Essa coluna era uma `string` separada por virgula, ex: (Nicolas, Pedro, Ana, ...), então primeiro a converti em array para conseguir trabalhar

---
<br>

### Criando as Tabelas DIM
```python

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
```

#### 📐 Criando as Tabelas Dimensão (DIM)
-   As tabelas de dimensão foram construídas a partir dos dados brutos dos arquivos CSV e JSON. Em cada uma delas, foi aplicado um mecanismo de geração de **ID único** por registro, utilizando os recursos `Window.orderBy` e `row_number()` do PySpark.

    ---

#### 🔁 `Window.orderBy`;
-   O `Window.orderBy` define a **ordenação lógica** das linhas dentro de uma "janela" (ou seja, um agrupamento de dados para o qual uma função analítica será aplicada). No contexto do projeto, ele foi utilizado para garantir que o cálculo de `row_number()` gere IDs consistentes e determinísticos para cada linha.

Exemplo:
```python
window_diretor = Window.orderBy("nome_diretor")
``` 

#### 🔢 `row_number()`
-   A função row_number() gera um número sequencial (a partir de 1) para cada linha dentro da janela definida. É usada para `criar IDs únicos artificiais para as tabelas` de dimensão, mesmo quando os dados originais não possuem uma chave primária.

---
<br>

### Criando a Fato Filme

#### # 1. Join CSV + JSON, priorizando dados do JSON
```python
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
```

-   No processo de união dos dados de filmes provenientes dos arquivos CSV e JSON, foi realizada uma junção (`join`) pela chave `id_filme`, com prioridade para os valores presentes no JSON. Essa priorização foi feita com o uso da função `coalesce()`.

    ---

#### 🛠️ `coalesce(col1, col2)`

A função `coalesce()` retorna o **primeiro valor não nulo** entre os argumentos fornecidos. No código acima, ela foi utilizada para:

- Priorizar os dados do JSON sempre que disponíveis
- Usar os dados do CSV **apenas como fallback** (quando o valor no JSON for nulo)

Exemplo:
```python
coalesce(col("json.duracao"), col("csv.duracao")).alias("duracao")
```

---
<br>

#### 2; Join com as tabelas DIM 
```python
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

```

#### 3. seleção final das colunas
```python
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
```

---
<br>


### 🗂️ Salvando em Parquet e Gerando as Tabelas no AWS Glue Data Catalog

Nesta etapa, as tabelas da camada *Refined* foram **registradas diretamente no Glue Data Catalog via código**, sem uso de Crawlers. Para isso, foi utilizado um laço `for` que percorre todas as tabelas processadas, salvando os dados em formato **Parquet** no S3 e registrando as definições no catálogo.

```python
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

    # Converte para DynamicFrame (formato exigido pelo Glue para integração com o Catalog)
    dyf = DynamicFrame.fromDF(df, glueContext, f"dyf_{nome}")

    # Cria o "sink" que define onde e como os dados serão escritos no S3 e no Catalog
    sink = glueContext.getSink(
        path=path_completo,                       # Caminho S3 onde os dados estão armazenados
        connection_type="s3",                     # Tipo de conexão (no caso, S3)
        updateBehavior="UPDATE_IN_DATABASE",      # Atualiza a tabela se ela já existir no Glue Catalog
        partitionKeys=[],                         # Sem particionamento definido neste caso
        enableUpdateCatalog=True,                 # Habilita a criação/atualização no Glue Catalog
        transformation_ctx=f"datasink_{nome}"     # Nome do contexto da transformação (rastreável no Glue)
    )

    # Define o banco de dados e o nome da tabela no Glue Catalog
    sink.setCatalogInfo(
        catalogDatabase=database_glue,            # Nome do banco de dados no Glue
        catalogTableName=nome                     # Nome da tabela a ser criada ou atualizada
    )

    sink.setFormat("glueparquet")                 # Define o formato de escrita como Parquet (com Snappy)
    sink.writeFrame(dyf)                          # Escreve os dados no S3 e registra no Glue Catalog

    
    print(f"🧠 Tabela {nome} registrada no Glue Catalog: {database_glue}.{nome}")

print("✅ ETL COMPLETO! Todas as tabelas foram processadas e registradas com sucesso.")
job.commit()

```

-   O `PATH dentro do S3`  dos arquivos fica assim: bucket/Refined/filmes/dim_artistas/ano/mes/dia/nome_parquet.snappy.parquet

---

<br><br><br>


<a id="conclusao"></a>

---

### ✅ Conclusão

Este desafio reforçou minhas habilidades práticas no uso dos serviços da AWS, incluindo: **Glue**, **Data Catalog**, **Athena** e **CloudWatch**.

#### 📌 Principais aprendizados:

- Como **criar, configurar e executar** Visual ETL Jobs;
- Como **criar tabelas** no **AWS Data Catalog** por codigo;
- Como **acessar tabelas** registradas no **Data Catalog** através do **Athena**.