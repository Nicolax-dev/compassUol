
<a id="desafio-pratico"></a>
## 🚀 Desafio Prático
> [**Voltar ao Resumo ⬅️**](../README.md)

### 🎯 Objetivo

Criar um **dashboard** via **AWS QuickSight** utilizando os dados das tabelas do **AWS Athena** que coletamos e tratamos durante o Desafio de Filmes e Séries.

---

<br>

## Perguntas Elaboradas para o Desafio

**`OBS`**: As perguntas foram ajustadas para se adequar às novas análises definidas para meu dashboard.

### Perguntas Antigas:

1. 🎥 **Sobre os Filmes**
    - Existe alguma correlação entre tempo de duração e nota média?
    - Quantos gêneros distintos um filme pode ter? Há algum padrão?

2. 👤 **Sobre os Artistas**
    - Quais artistas participaram de mais filmes com notas médias elevadas?
    - Há alguma relação entre o ano de nascimento do artista e os papéis desempenhados?
    - Quais artistas participaram dos filmes mais populares (maior número de votos)?
    - Quantos artistas faleceram no mesmo ano do lançamento do filme?

3. 🌍 **Análises por País, Idioma e Certificações**
    - Quantos filmes foram produzidos nos EUA e quantos na Índia?

4. 👥 **Informações sobre Elencos e Diretores**
    - Quais diretores dirigiram mais de um filme na base?

### Novas Perguntas:

1. 🎥 **Sobre os Filmes**
    - Qual é a correlação entre tempo de duração e nota média?
    - Qual é a quantidade de gêneros que um filme pode ter?

2. 👤 **Sobre os Artistas**
    - Quais artistas participaram de filmes com notas médias > 6?
    - Há relação entre o ano de nascimento do artista e a quantidade de papéis desempenhados?
    - Quantos artistas faleceram no mesmo ano do lançamento do filme?

3. 🌍 **Análises por País, Idioma e Certificações**
    - Quantos filmes foram produzidos nos EUA e quantos na Índia?

4. 👥 **Informações sobre Diretores**
    - Quais são os diretores dos filmes com as maiores notas médias?

---

## 📚 Índice

- [🚀 Desafio Prático](#desafio-pratico)
- [📁 Entregáveis](#entregaveis-do-desafio)
- [⚙️ Tecnologias Utilizadas](#tecnologias-utilizadas)
- [🧩 Etapas do Desafio](#etapas-do-desafio)
  - [📌 Etapa 1 — Criar as Views das Análises](#etapa-1-criar-views)
  - [📌 Etapa 2 — Carregar as Views no AWS QuickSight](#etapa-2-carregar-view)
  - [📌 Etapa 3 — Criar o Dashboard](#etapa-3-criar-dash)
- [✅ Conclusão](#conclusao)

---

<a id="entregaveis"></a>

### 📁 Entregáveis do Desafio

| Arquivo/Item                                                         |
|----------------------------------------------------------------------|
| `docs/` (código, comentários e demais artefatos desenvolvidos)       |
| `.md` (evidências e documentação)                                    |
| `imgs/` (imagens das execuções e resultados)                         |
| `.pdf` (arquivo do dashboard desenvolvido)                           |

---

<a id="tecnologias-utilizadas"></a>
### ⚙️ Tecnologias Utilizadas

- AWS IAM
- AWS Athena
- AWS S3
- AWS QuickSight

---

<a id="etapa-1-criar-views"></a>

## 📌 Etapa 1 — Criar as Views das Análises  

### view_artistas
```sql
CREATE OR REPLACE VIEW view_artistas_limpos AS
SELECT *
FROM dim_artistas
WHERE 
    personagem IS NOT NULL AND
    nome_artista IS NOT NULL AND
    ano_nascimento IS NOT NULL AND
    ano_falecimento IS NOT NULL AND
    id_filme IS NOT NULL AND
    id_artista IS NOT NULL
```
---
<br>

### view_diretores
```sql
CREATE OR REPLACE VIEW view_diretores_limpos AS
SELECT *
FROM dim_diretores
WHERE 
    nome_diretor IS NOT NULL AND
    id_filme IS NOT NULL AND
    id_diretor IS NOT NULL
```
---
<br>

### view_generos
```sql
CREATE OR REPLACE VIEW view_generos_limpos AS
SELECT *
FROM dim_generos
WHERE 
    id_filme IS NOT NULL AND
    generos IS NOT NULL AND
    genero_principal IS NOT NULL
```
---
<br>

### view_pais_producao
```sql
CREATE OR REPLACE VIEW view_pais_producao_limpo AS
SELECT *
FROM dim_pais_producao
WHERE 
    id_filme IS NOT NULL AND
    nome_pais IS NOT NULL AND
    id_pais IS NOT NULL
```
---
<br>

### view_tempo
```sql
CREATE OR REPLACE VIEW view_tempo_limpo AS
SELECT *
FROM dim_tempo
WHERE 
    id_tempo IS NOT NULL AND
    id_filme IS NOT NULL AND
    data_lancamento IS NOT NULL AND
    flag_data_completa IS NOT NULL AND
    semestre IS NOT NULL AND
    trimestre IS NOT NULL AND
    ano IS NOT NULL AND
    mes IS NOT NULL AND
    dia IS NOT NULL
```
---
<br>

### view_fato
```sql
CREATE OR REPLACE VIEW view_fato_filme AS
SELECT *
FROM fato_filme
WHERE 
    id_filme IS NOT NULL AND
    fk_genero_filme IS NOT NULL AND
    fk_artista IS NOT NULL AND
    fk_pais IS NOT NULL AND
    fk_diretor_filme IS NOT NULL AND
    fk_tempo IS NOT NULL AND
    duracao IS NOT NULL AND
    nota_media IS NOT NULL AND
    numero_votos IS NOT NULL
```
---
<br>

### vw_artistas_faleceram
```sql
CREATE OR REPLACE VIEW vw_artistas_faleceram_no_ano AS
SELECT
    a.nome_artista,
    a.ano_nascimento,
    a.ano_falecimento,
    t.ano AS ano_lancamento,
    f.id_filme
FROM
    view_artistas_limpos a
JOIN
    view_fato_filme f ON a.id_artista = f.fk_artista AND a.id_filme = f.id_filme
JOIN
    view_tempo_limpo t ON f.fk_tempo = t.id_tempo
WHERE
    a.ano_falecimento IS NOT NULL
```
---
<br>

### vw_diretores_join_fato
```sql
CREATE OR REPLACE VIEW vw_diretores_join_fato AS
SELECT distinct 
    d.nome_diretor,
    f.id_filme,
    f.nota_media,
    f.duracao,
    f.numero_votos
FROM 
    view_diretores_limpos d
JOIN 
    view_fato_filme f
    ON d.id_filme = f.id_filme;
```
---
<br><br><br><br>

<a id="etapa-2-carregar-view"></a>

## 📌 Etapa 2 — Carregar as Views no AWS QuickSight

### 1. Carregar as Views do Athena

Para carregar as views no QuickSight, siga os passos abaixo:

1. Acesse a aba lateral esquerda e clique em **Dataset**.
2. No canto superior direito, clique no botão **New Dataset**.
3. Uma nova tela será exibida com as opções de entrada de dados. Clique em **Athena**.
4. Na tela seguinte, insira o nome do seu data source em **Data source name**. Em **Athena workgroup**, mantenha a opção **primary**.
5. Em seguida, aparecerá uma lista com suas tabelas no AWS Athena. Selecione a tabela desejada e clique em **Select**.
6. Na tela seguinte, você terá a opção de escolher entre **SPICE** ou **Directly query your data**. Selecione **SPICE** e clique em **Visualize**. Depois, clique em **Create**.

> Pronto! Seus dados estão carregados e prontos para a criação de dashboards.

![New Dataset](../Evidencias/desafio/aws_quicksigth/criar_viw/01_carregar_data.png) 
![select entrada](../Evidencias/desafio/aws_quicksigth/criar_viw/02_selecionado_entrada_data.png)
![name_data-source](../Evidencias/desafio/aws_quicksigth/criar_viw/03_nome_data_source.png)
![escolha_tab](../Evidencias/desafio/aws_quicksigth/criar_viw/04_escolha_tab.png)
![tipo leitura](../Evidencias/desafio/aws_quicksigth/criar_viw/05_tipo_leitura_tab.png)

---
<br><br><br><br>

<a id="etapa-3-criar-dash"></a>

## 📌 Etapa 3 — Criar o Dashboard

Para criar o dashboard, siga os passos abaixo:

1. **Criar uma nova análise**:
   - Acesse **Analyse** no menu lateral e clique em **New Analysis**.
   - Selecione uma view para começar, clicando em uma das opções disponíveis.
   - Em seguida, clique em **Use in Analysis** e depois em **Create**.

> Pronto! Agora é só criar seus gráficos e realizar suas análises.

![01](../Evidencias/desafio/aws_quicksigth/criar_analise/01_criar_new_analyse.png)
![02](../Evidencias/desafio/aws_quicksigth/criar_analise/02_selecina_view.png)
![03](../Evidencias/desafio/aws_quicksigth/criar_analise/03_.png)

---

<br><br><br>

2. **Criar os gráficos**:

> Meu dashboard conterá gráficos e tabelas, incluindo: **Key Performance Indicator (KPI)**, **Donut Chart**, **Scatter Plot**, **Table**, **Horizontal Bar Chart** e **Vertical Stacked Bar Chart**. 

**Abaixo, colarei as imagens de cada gráfico, seguidas de uma explicação sobre a view utilizada e se há algum filtro aplicado.**

![kpi](../Evidencias/desafio/aws_quicksigth/graficos_criados/kpi.png)

Para criar cada respectivo KPI, utilizei esta view com os seguintes campos:

1. Filmes -> view_fato_filme
    -   Value -> id_filme (Count)

2. Média Notas -> view_fato_filme
    -   Value -> nota_media (Median)

3. Diretores -> view_diretores_limpos
    -   Value -> id_diretor (Count distinct)

4. Artistas -> vw_artistas_faleceram_no_ano
    -   Value -> nome_artista (Count distinct)

5. Países -> view_pais_producao_limpo
    -   Value -> nome_pais (Count distinct)  

---
<br><br><br>

![donut](../Evidencias/desafio/aws_quicksigth/graficos_criados/donut.png)

Para criar o gráfico Donut Chart:

-   View: view_pais_producao_limpo 
-   GROUP/COLOR: nome_pais
-   VALUE: id_filme (Count)

---
<br><br><br>

![scatter_plot](../Evidencias/desafio/aws_quicksigth/graficos_criados/scatter_plot.png)

Gráfico Scatter Plot:

-   View: view_fato_filme
-   X AXIS: duracao
-   Y AXIS: nota_media

---
<br><br><br>

![tabela](../Evidencias/desafio/aws_quicksigth/graficos_criados/tabela.png)

Tabela:

- View: vw_artistas_faleceram_no_ano
-   GROUP BY: nome_artista, ano_nascimento, ano_falecimento, id_filme, ano_lancamento   

Ela contém um filtro por **morreu_no_ano_filme**:
-   Filter type: custom filter
-   Filter condition: Contains
-   Value: Sim 
-   Null options: Exclude nulls

---
<br><br><br>

![vertical](../Evidencias/desafio/aws_quicksigth/graficos_criados/vertical.png)

Gráfico Vertical:
-   X AXIS: ano_nascimento
-   VALUE: personagem (Count)

---
<br><br><br>

![horizontal-01](../Evidencias/desafio/aws_quicksigth/graficos_criados/horizontal-01.png)

Gráfico Horizontal:

-   View: view_artistas_limpos
-   Y AXIS: nome_artista
-   Value: nota_media (Median)
-   GROUP/COLOR: nota_media

Ela contém um filtro por **nota_media**:
-   Aggregation: Average
-   Filter condition: Greater than
-   Minimum value: 6
-   NULL options: Exclude nulls

---
<br><br><br>

![horizontal-02](../Evidencias/desafio/aws_quicksigth/graficos_criados/horizontal-02.png)

Gráfico Horizontal:

-   View: view_artistas_limpos
-   Y AXIS: nome_diretor
-   Value: nota_media (Sum)
-   GROUP/COLOR: nota_media

Ela contém um filtro por **nota_media**:
-   Aggregation: Average
-   Filter condition: Greater than
-   Minimum value: 6
-   NULL options: Exclude nulls

---

<br><br><br>

<a id="conclusao"></a>

---

### ✅ Conclusão

Este desafio reforçou minhas habilidades práticas no uso dos serviços da AWS, incluindo: **Athena** e **QuickSight**.

#### 📌 Principais aprendizados:

- Como **criar, configurar e executar** visualizações e dashboards no AWS QuickSight;
- Como **criar tabelas, criar views e fazer joins** no **AWS Athena**;
