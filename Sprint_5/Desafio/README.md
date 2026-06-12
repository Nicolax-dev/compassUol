<a id="desafio-pratico"></a>
## 🚀 Desafio Prático
> [**Voltar ao Resumo⬅️**](../README.md)

Nesta sprint, aprofundei meus conhecimentos em computação em nuvem utilizando AWS, explorei os serviços da `AWS Lambda` e `consuno de API`, fora isso continuei aplicando os conceitos adquiridos nas sprints anteriores.

---

## 📚 Índice

- [🚀 Desafio](#desafio-pratico)
- [📁 Entregáveis](#entregaveis-do-desafio)
- [⚙️ Tecnologias Utilizadas](#tecnologias-utilizadas)
- [🧩 Etapas do Desafio](#etapas-do-desafio)
  - [📌 Etapa 1 — Upload dos Dados](#etapa-1-upload-dos-dados)
  - [📌 Etapa 2 — Codigo para AWS Lambda](#etapa-2-analise-dos-dados)
- [✅ Conclusão](#conclusao)

---

<a id="entregaveis"></a>
## 📁 Entregáveis do Desafio 

| Arquivo/Item                                                         |
|----------------------------------------------------------------------|
| `docs/` (código, comentários e demais artefatos desenvolvidos)       |
| `.md` (evidências e documentação)                                    |
| `imgs/` (imagens das execuções e resultados)                         |
| `JSON` e `CSV` (dados processados e gerados)                         |

| Arquivos extras que eu criei                     |
|--------------------------------------------------|
| `notebooks/` (arquivos auxiliares do desafio)    |

---

<a id="tecnologias-utilizadas"></a>
## ⚙️ Tecnologias Utilizadas

- Python
- Jupyter Notebook (para explorar os CSVs e testar códigos)
- AWS Lambda
- Docker 

---

### Perguntas Elaboradas para o Desafio

🎥 **Sobre os Filmes**
- Existe alguma correlação entre tempo de duração e nota média?
- Quantos gêneros distintos um filme pode ter? Há algum padrão?

👤 **Sobre os Artistas**
- Quais artistas participaram de mais filmes premiados ou com notas altas?
- Há alguma relação entre o ano de nascimento do artista e os papéis desempenhados?
- Quantos artistas faleceram no mesmo ano do lançamento do filme?

🌍 **Análises por país, idioma e certificações**
- Quantos filmes foram produzidos nos EUA e quantos na Índia?

👥 **Informações sobre elencos e diretores**
- Quais diretores dirigiram mais de um filme na base?

---

### 📂 Organização local dos arquivos:

```
ComapassUol/
├── Sprint_5/
│ └── data/
│       └── csv/
│       |   └── movies.csv
│       |    └── series.csv
│       └── json/
│          
├── desafio/
        └── etapa_1/
        |       └── Dockerfile
        |        └── requirements.txt
        |        └── uploader.py
        └── etapa_2/
                └── lambda_layer/  
                └── cod_lambda-local.py 
                └── cod_lambda.py
        └── notebooks/
```

🛑Observações:

**etapa_1**
- `json/` ➡ pasta que armazena os json dos testes locais

**etapa_2**
- `lambda_layer/` ➡ pasta que armazena a layer que criei para AWS Lambda
- `cod_lambda-local.py` ➡ teste do codigo lambda 
- `cod_lambda.py` ➡ codigo lambda definitivo
- `notebooks/` ➡ armazena os codigos para explorar os csv localmente

---

### 📂 Estrutura do bucket na AWS S3:

```
Bucket/
├── Layers/
├── Prossed/
├── Raw/
```

🛑Observações:

**etapa_1**
- `Raw/` ➡ pasta que armazena os CSV que esportei inicialmente(Filmes e Series)

**etapa_2**
- `Layers/` ➡ pasta que armazena a `layer que criei` para AWS Lambda
- `Processed/` ➡ pasta que armazena o `CSV que gerei` com os filmes selecionados 

---
<a id="etapas-do-desafio"></a>
## 🔍 Etapas do Desafio

<a id="etapa-1-upload-dos-dados"></a>
### 📌 Etapa 1 — Upload dos Dados

Criei um código em Python para rodar dentro de um container Docker. Esse código realiza o upload de dados locais para um bucket S3 na AWS.

---

**1. Estrutura inicial de pastas:**

        ComapassUol/
        ├── Sprint_5/
        │ └── data/
        │       └── csv/
        │           └── movies.csv
        │           └── series.csv
        │          
        ├── desafio/
                └── etapa_1/
                        └── Dockerfile
                        └── requirements.txt
                        └── uploader.py
     

**🛑 Observação:**
- Com o uso dos noteboocks gero mais arquivos dentro de `data/csv` 

---
<br>


**2. Dockerfile para construir a imagem**

``` python 
FROM python:3.11-slim

WORKDIR /app

# Primeiro copia apenas o requirements.txt para instalar dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Depois copia o resto
COPY . .

CMD ["python", "uploader.py"] 
```

#### Comando para executar via terminal
   
- Criar a img:

``` bash 
    docker build -t img-s3-uploader .
```

- Rodar container:

```bash 
docker run -it --rm -v "/d/Programas/CompassUol/Sprint_05/Desafio/data:/app/data" -v "/d/Programas/CompassUol/Sprint_05/Desafio/.env:/app/.env" img-s3-uploader
```
 
  
**🛑 Observações:**

- `"$(pwd)/data:/app/data"` →  Mapeia o diretório `data/` local para o caminho `/app/data` dentro do container, permitindo o acesso aos arquivos CSV

- `--env-file` → Carrega as variáveis de ambiente do arquivo `.env` local para dentro do container, permitindo que o código acesse as credenciais da AWS.
     <br><br>

3. Criei o código principal `uploader.py`
- `OBS:` vou sitar as partes que considero cruciais
<br>

Carrega variáveis de ambiente, configura o cliente AWS e envia os arquivos para o S3:

```python
try:
    load_dotenv('/app/.env', override=True)

    aws_access_key_id = os.getenv('AWS_ACCESS_KEY_ID')
    aws_secret_access_key = os.getenv('AWS_SECRET_ACCESS_KEY')
    aws_session_token = os.getenv('AWS_SESSION_TOKEN')
    aws_region = os.getenv('AWS_DEFAULT_REGION')

    if not aws_access_key_id or not aws_secret_access_key or not aws_session_token:
        raise ValueError("Credenciais AWS não encontradas nas variáveis de ambiente")

    print(f"✔ Variáveis de ambiente carregadas com sucesso! Região: {aws_region}\n")
except Exception as e:
    print(f'\n ❌ Erro ao carregar variaveis de ambiente: \n {e}')

```
<br>

🛑 Explicação:
- A biblioteca `dotenv` é usada para carregar variáveis do `.env` com segurança

- O `override=True` garante que qualquer valor já existente seja sobrescrito pelas variáveis do arquivo `.env.`
---
### Detalhes sobre a função **`Upload dos Arquivos`** 

📌 Regras a ser seguidas:
1. o PATH do arquivo no s3 tinha que seguir esse formato:
  - {nomo_bucket}/{camada}/{origem}/{formato}/{especificacao}/{ano}/{mes}/{dia}/{nome_arquivo}"

2. Ler os dois arquivos (filmes e series) no formato CSV e **sem filtrar os dados ou alterar os dados do CSV**

3. Gravar os dados no bucket s3, definido como `RAW Zone`

```python
# Upload dos Arquivos
def upload_files(file_path, bucket_name, camada, origem, formato, especificacao):
    try:
        # Valida se o arquivo existe
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Arquivo {file_path} não encontrado.")

        # Data atual
        hoje = datetime.today()
        ano = hoje.strftime('%Y')
        mes = hoje.strftime('%m')
        dia = hoje.strftime('%d')

        # Nome do arquivo
        nome_arquivo = os.path.basename(file_path)

        # Monta o object_name no padrão exigido
        object_name = f"{camada}/{origem}/{formato}/{especificacao}/{ano}/{mes}/{dia}/{nome_arquivo}"

        # Faz o upload
        s3.upload_file(file_path, bucket_name, object_name)

        print(f"\n✔ Upload concluído com sucesso.")
        print(f"📦 Bucket: {bucket_name}")
        print(f"📁 Caminho: {object_name}")

    except Exception as e:
        print(f"❌ Ocorreu um erro no upload: {e}")
```
---
<br><br>

### **Função principal de execução**

Utilizo o padrão `if __name__ == '__main__':` para garantir que a execução só ocorra se o script for chamado diretamente (evita execuções indesejadas ao importar).

```python
if __name__ == '__main__':
    bucket_name = 'bk-desafio-filmes-series'
    file_path_1 = '/app/data/csv/movies.csv'
    file_path_2 = '/app/data/csv/series.csv'

    if s3:
        if is_valid_bucket_name(bucket_name):
            create_bucket(s3, bucket_name)
        else:
            print(f"❌ Nome de bucket inválido: '{bucket_name}'")

        
        if not os.path.exists(file_path_1):
            raise FileNotFoundError(f"Arquivo não encontrado no container: {file_path_1}")

        upload_files(
            file_path=file_path_1,
            bucket_name = 'bk-desafio-filmes-series',
            camada='Raw',
            origem='Local',
            formato='CSV',
            especificacao='Movies'
        )

        if not os.path.exists(file_path_2):
            raise FileNotFoundError(f"Arquivo não encontrado no container: {file_path_2}")

        upload_files(
            file_path=file_path_2,
            bucket_name = 'bk-desafio-filmes-series',
            camada='Raw',
            origem='Local',
            formato='CSV',
            especificacao='Series'
        )

    else:
        print("❌ Cliente S3 não foi criado. Abandonando execução.")
```

🛑 Observação:

- `if __name__ == '__main__':` →  Esse padrão é usado para indicar o ponto de entrada principal do

script. Ele funciona assim:

   >    Quando o script é executado diretamente, o bloco dentro desse if é executado. Se o script for apenas importado por outro módulo, o bloco não será executado automaticamente.

--- 

### Imagens evidenciando a criação da imagem e enviando os arquivos



![01](../Evidencias/Desafio/etapa_1/1_criando_img-container.png)

![02](../Evidencias/Desafio/etapa_1/2_verificando_criacao_img.png)

![03](../Evidencias/Desafio/etapa_1/3_upload_files.png)

---
<br><br><br>



<a id="etapa-2-analise-dos-dados"></a>
### 📌 Etapa 2 — Código para o AWS Lambda

Para evitar gastos desnecessários durante o desenvolvimento, a lógica da função Lambda foi testada localmente no arquivo `cod_lambda-local.py`. Após a validação, o código foi adaptado para o arquivo `cod_lambda.py`, que será executado diretamente na AWS Lambda.

--- 
<br>



**1. Estrutura final de pastas Locais:**
```
ComapassUol/
├── Sprint_5/
│ └── data/
│       └── csv/
│       |   └── movies.csv
│       |    └── series.csv
│       └── json/
│          
├── desafio/
        └── etapa_1/
        |       └── Dockerfile
        |        └── requirements.txt
        |        └── uploader.py
        └── etapa_2/
                └── lambda_layer/  
                └── cod_lambda-local.py 
                └── cod_lambda.py
        └── notebooks/
```

---
<br>



1. Estruturação da função principal  `lambda_handler(event, context):`

    Essa função é` obrigatória` na AWS Lambda, pois é o ponto de entrada chamado automaticamente pela AWS ao disparar a função — seja por eventos S3, API Gateway, agendamentos, entre outros.

    -   `event`	Contém os dados do evento que acionou a função. (Ex: corpo da requisição, dados do S3, etc.)
    -   `context`	Informações sobre a execução da função (tempo restante, ID, nome da função, etc).

    A função `lambda_handler(event, context)` serve como ponto de entrada obrigatório para o seu código, como se fosse o `main() `em outras linguagens.

    ---
    <br>

2.  Carregamento das variáveis de ambiente

```python 
    try:
        tmdb_key_api = os.getenv('API_KEY_TMDB')
        omdb_key_api = os.getenv('API_KEY_OMDB')
        print("✔ Status das chaves API:")
        print(f"TMDB: {'✅ Carregada' if tmdb_key_api else '❌ Não encontrada'}")
        print(f"OMDB: {'✅ Carregada' if omdb_key_api else '❌ Não encontrada'}")

        url_tmdb_base = os.getenv('URL_TMDB', 'https://api.themoviedb.org/3')
        url_omdb_base = os.getenv('URL_OMDB', 'http://www.omdbapi.com')
        print("✔ Status das url API:")
        print(f"TMDB: {'✅ Carregada' if url_tmdb_base else '❌ Não encontrada'}")
        print(f"OMDB: {'✅ Carregada' if url_omdb_base else '❌ Não encontrada'}")

    except Exception as e:
        print(f'\n❌ Erro ao carregar variáveis: {e}')
        return {'statusCode': 500, 'body': 'Erro ao carregar variáveis de ambiente.'}
```

**🛑 Obsevação:**

No ambiente local, essas variáveis são definidas no arquivo `.env` 

Na AWS, elas devem ser configuradas diretamente em: `Configuration/Envionment variables`.

Além disso, **não é necessário fornecer credenciais da AWS manualmente**, pois, dentro da Lambda, o serviço já possui permissões definidas por funções IAM associadas.

   ![img-armazenando-var-AWS](../Evidencias/Desafio//etapa_2/armazenando_var_lambda_AWS.png)

 ---
 <br>

 

 3. Defini algumas `variaveis` e um `laço for` que usarei ao decorrer do codigo

 ```python 
    bucket_name = 'bk-desafio-filmes-series'
    caminho_csv = 'Processed/Local/CSV/MovieCatalog/2025/06/13/filmes_selecionados.csv'
    df_filmes = ler_csv_s3(bucket_name, caminho_csv)

    filmes_tmdb = []
    filmes_omdb = []

    for index, row in df_filmes.iterrows():

    caminho_tmdb = '/tmp/dados_filmes_tmdb.json'
    caminho_omdb = '/tmp/dados_filmes_omdb.json'
    exportar_json_limitado(filmes_tmdb, caminho_tmdb, limite_mb=10)
    exportar_json_limitado(filmes_omdb, caminho_omdb, limite_mb=10)

    s3_client = boto3.client('s3')
    upload_files(
        file_path=caminho_tmdb,
        bucket_name=bucket_name,
        camada='Raw',
        origem='TMDB',
        formato='JSON',
        especificacao='RawAPIResponse'
    )
    upload_files(
        file_path=caminho_omdb,
        bucket_name=bucket_name,
        camada='Raw',
        origem='OMDB',
        formato='JSON',
        especificacao='RawAPIResponse'
    )

    return {
        'statusCode': 200,
        'body': 'Upload finalizado com sucesso.'
    }
 ```

**🛑 Observaçõe:**

1. `for index, row in df_filmes.iterrows(): ` -> percorre o DataFrame gerado pela leitura do CSV `filmes_selecionados.csv` armazenado no S3.

2. `caminho_tmdb = '/tmp/dados_filmes_tmdb.json'` e `caminho_omdb = '/tmp/dados_filmes_omdb.json'` -> são listas que armazenam os dados coletados das APIs para depois exportalo ao bucket.    
    
    Porque usar a pasta /tmp/ na AWS Lambda:
    -   É o único diretório com permissão de escrita na AWS Lambda.
    -   Evita erros de permissão.
    -   Garante compatibilidade com bibliotecas que exigem caminhos de arquivo.
    -   Permite gerar arquivos intermediários necessários antes do envio ao S3.
    -   Permite controle e validação do tamanho do arquivo antes do upload para S3, por exemplo.
    -  **A própria documentação oficial da AWS recomenda**

    > Sem o uso de /tmp/, qualquer tentativa de gravar arquivos no disco resultará em erro de permissão (PermissionError), pois o restante do sistema de arquivos é somente leitura.


3. ` upload_files` -> executa a função de `upload_files` e passa seus paramertros para a gravação no bucket.


    #### Detalhes sobre a função **`Upload dos Arquivos`** 

    📌 Regras a ser seguidas:
    1. o PATH do arquivo no s3 tinha que seguir esse formato:
    - {nomo_bucket}/{camada}/{origem}/{formato}/{especificacao}/{ano}/{mes}/{dia}/{nome_arquivo}"

    2. Os JSON gerados não pode ser maior que `10mb`

    3. Não agrupar JSON com estruturas difernetes

    4. Gravar os dados no bucket s3, definido como `RAW Zone`, mantendo o formato da origem JSON e com no maximo 100 registros cada arquivo 



4. ```return { 'statusCode': 200, 'body': 'Upload finalizado com sucesso.' }``` -> Esse retorno é padrão em funções Lambda, especialmente quando conectadas a outros serviços como API Gateway, EventBridge ou Step Functions. Indica que a execução foi concluída com sucesso...

---
<br>



### 🔁 Explicação do laço for de coleta de dados

Esse laço percorre linha por linha do DataFrame df_filmes, que foi carregado a partir de um CSV armazenado no S3. Para cada filme listado no CSV, ele tenta buscar e consolidar os dados enriquecidos das APIs TMDB e OMDB.

```python 

    for index, row in df_filmes.iterrows():
        print(f"Processando filme {index + 1} de {len(df_filmes)}: {row.get('tituloOriginal', 'Sem título')}")

        imdb_id = str(row.get('idIMDB') or row.get('id')).strip()
        titulo_csv = row['tituloOriginal']
        
        if not imdb_id or imdb_id == 'nan':
            print(f"⚠️ IMDb ID ausente para '{titulo_csv}', pulando.")
            continue

        try:
            # Buscar no TMDB por IMDb ID
            url_find = f"{url_tmdb_base}/find/{imdb_id}?api_key={tmdb_key_api}&external_source=imdb_id"
            res_find = requests.get(url_find)
            res_find.raise_for_status()
            movie_results = res_find.json().get('movie_results', [])

            if not movie_results:
                fallback = buscar_por_titulo_tmdb(titulo_csv, tmdb_key_api)
                if fallback:
                    id_tmdb = fallback['id']
                    url_details = f"{url_tmdb_base}/movie/{id_tmdb}?api_key={tmdb_key_api}&language=pt-BR"
                    res_details = requests.get(url_details)
                    res_details.raise_for_status()
                    movie = res_details.json()
                else:
                    print(f"❌ Filme não encontrado no TMDB: {titulo_csv} (IMDb: {imdb_id})")
                    continue
            else:
                id_tmdb = movie_results[0]['id']
                url_details = f"{url_tmdb_base}/movie/{id_tmdb}?api_key={tmdb_key_api}&language=pt-BR"
                res_details = requests.get(url_details)
                res_details.raise_for_status()
                movie = res_details.json()

            # Buscar elenco e diretor (credits)
            url_credits = f"{url_tmdb_base}/movie/{id_tmdb}/credits?api_key={tmdb_key_api}&language=pt-BR"
            res_credits = requests.get(url_credits)
            res_credits.raise_for_status()
            credits = res_credits.json()
            elenco = ", ".join([actor['name'] for actor in credits.get('cast', [])[:5]])
            diretores = ", ".join([crew['name'] for crew in credits.get('crew', []) if crew['job'] == 'Director'])

            # Buscar palavras-chave
            url_keywords = f"{url_tmdb_base}/movie/{id_tmdb}/keywords?api_key={tmdb_key_api}"
            res_keywords = requests.get(url_keywords)
            res_keywords.raise_for_status()
            keywords = ", ".join([k['name'] for k in res_keywords.json().get('keywords', [])])

            certificacao_br = buscar_certificacao(id_tmdb, 'BR')
            certificacao_us = buscar_certificacao(id_tmdb, 'US')

            tmdb_data = {
                'ID_IMDb': imdb_id,
                'ID_TMDB': id_tmdb,
                'Titulo_CSV': titulo_csv,
                'Titulo_TMDB': movie.get('title'),
                'Titulo_Original': movie.get('original_title'),
                'Idioma_Original': movie.get('original_language'),
                'Data_Lancamento': movie.get('release_date'),
                'Duracao': movie.get('runtime'),
                'Sinopse': movie.get('overview'),
                'Nota_Media': movie.get('vote_average'),
                'Votos': movie.get('vote_count'),
                'Tagline': movie.get('tagline'),
                'Status': movie.get('status'),
                'Orcamento': movie.get('budget'),
                'Receita': movie.get('revenue'),
                'Generos': ", ".join([g['name'] for g in movie.get('genres', [])]),
                'Produtoras': ", ".join([p['name'] for p in movie.get('production_companies', [])]),
                'Paises_Producao': ", ".join([c['name'] for c in movie.get('production_countries', [])]),
                'Idiomas_Falados': ", ".join([l['name'] for l in movie.get('spoken_languages', [])]),
                'Poster_URL': f"https://image.tmdb.org/t/p/w500{movie.get('poster_path')}" if movie.get('poster_path') else None,
                'Homepage': movie.get('homepage'),
                'Popularidade': movie.get('popularity'),
                'Certificacao_BR': certificacao_br,
                'Certificacao_US': certificacao_us,
                'Elenco_Principal': elenco,
                'Diretores': diretores,
                'Palavras_Chave': keywords,
            }
            filmes_tmdb.append(tmdb_data)

            # Dados OMDB
            omdb_data = get_omdb_data(imdb_id)
            omdb_info = {
                'ID_IMDb': imdb_id,
                'Titulo_CSV': titulo_csv,
                'Classificacao_IMDb': omdb_data.get('imdbRating'),
                'Premios': omdb_data.get('Awards'),
                'Metascore': omdb_data.get('Metascore'),
                'Atores': omdb_data.get('Actors'),
                'Diretor': omdb_data.get('Director'),
                'Pais': omdb_data.get('Country'),
                'Tipo': omdb_data.get('Type'),
                'DVD': omdb_data.get('DVD'),
                'BoxOffice': omdb_data.get('BoxOffice'),
            }
            filmes_omdb.append(omdb_info)

            time.sleep(0.1)

        except Exception as e:
            print(f"⚠️ Erro com '{titulo_csv}' ({imdb_id}): {str(e)}")
            continue
```

**✅ Etapas detalhadas:**

1. Mensagem de progresso

    ```python 
    print(f"Processando filme {index + 1} de {len(df_filmes)}: {row.get('tituloOriginal', 'Sem título')}")
    ```

    Ajuda a acompanhar no log qual filme está sendo processado e em qual posição da lista total.

    ---

2. Recuperação e validação do IMDb ID

    ``` python
    imdb_id = str(row.get('idIMDB') or row.get('id')).strip()
    ```

    Busca o `idIMDB` (ou `id` como alternativa) da linha atual. Se estiver ausente ou inválido, o código pula esse filme.

    ---

3. Busca de dados no TMDB usando o IMDb ID

    ```python 
        url_find = f"{url_tmdb_base}/find/{imdb_id}?api_key={tmdb_key_api}&external_source=imdb_id"
    ```

    Tenta localizar o filme diretamente no TMDB via IMDb ID. Se não encontrar, executa um fallback por título com a função:

    ```python
        fallback = buscar_por_titulo_tmdb(titulo_csv, tmdb_key_api)
    ```

    ---

4. Coleta de detalhes adicionais no TMDB (caso encontrado)

    -   Informações do filme: title, overview, release_date, genres, etc.
    -   Elenco e diretores (via endpoint /credits)
    -   Palavras-chave (via endpoint /keywords)
    -   Certificações de classificação indicativa para o Brasil e EUA (função buscar_certificacao)

    > Esses dados são reunidos em um dicionário tmdb_data e adicionados à lista filmes_tmdb.

    --- 

5. Coleta dos dados via OMDB.

    Após o TMDB, o código consulta a API do OMDB com a função:

    ``` python 
    omdb_data = get_omdb_data(imdb_id)
    ```
    A resposta traz dados como:
    -   Classificação IMDb
    -   Prêmios
    -   Metascore
    -   Diretores, atores, país, tipo, receita etc.
    > Os dados são armazenados na lista filmes_omdb.

    ---

6. Controle de taxa (rate limit)
    
    ```python 
        time.sleep(0.1)
    ```

    Evita sobrecarregar a API e reduz risco de bloqueios temporários, respeitando o limite de requisições por segundo das APIs.

    ---

7. Tratamento de exceções

    ```python
        Tratamento de exceções
    ```

    Caso qualquer erro ocorra durante a coleta dos dados (como erro de rede, dados ausentes ou problema na resposta), o erro é registrado e o loop continua com o próximo filme, sem interromper a execução.

    ---
    <br>
    
**🛑 Observação:**

Tratamentos aplicados aos valores de `tmdb_data{}`

1. `.get(..., [])` + `join([...])`

    Usado em:

    ```python 
        "Generos": ", ".join([g['name'] for g in movie.get('genres', [])])
    ```

    O que está acontecendo:
    -   `movie.get('genres', []):`

        Tenta pegar a lista de gêneros (genres) retornada pela API.

        Se não existir (ou vier None), retorna uma lista vazia por padrão ([]) — evita erro ao tentar iterar.

    -  `[g['name'] for g in ...]:`

        Cria uma lista com o nome de cada gênero.

    -   `", ".join(...):`

        Junta os nomes com vírgulas.

    ---

2.  `if movie.get('poster_path') else None`
    
    Usado em:

    ```python 
        'Poster_URL': f"https://image.tmdb.org/t/p/w500{movie.get('poster_path')}" if movie.get('poster_path') else None,
    ```
    O que está acontecendo:
    -   `movie.get('poster_path'):`

        Tenta pegar o caminho da imagem do pôster.

    -   `if movie.get(...) else None:`

        Se for None, não tenta montar a URL e retorna None.


---
<br><br>



### 🛠️ Função Auxiliar: buscar_certificacao(id_tmdb, pais='BR')

**🔎 O que essa função faz?**

Essa função busca a classificação indicativa de um filme (como "L", "12", "18 anos", etc.) para um determinado país (por padrão, o Brasil — 'BR'), a partir do seu ID no TMDB.

```python
def buscar_certificacao(id_tmdb, pais='BR'):
    try:
        url = f"{url_tmdb_base}/movie/{id_tmdb}/release_dates?api_key={tmdb_key_api}"
        res = requests.get(url)
        res.raise_for_status()
        results = res.json().get('results', [])
        for item in results:
            if item['iso_3166_1'] == pais:
                for release in item.get('release_dates', []):
                    cert = release.get('certification')
                    if cert:
                        return cert
                return "Não classificado"
        return "Indisponível"
    except Exception as e:
        print(f"⚠️ Erro ao buscar certificação ({pais}) para TMDB ID {id_tmdb}: {e}")
        return "Erro"
```

**✅ Etapas da função:**

1. Monta a URL de consulta ao TMDB:
    -   Endpoint usado: `/movie/{id}/release_dates`
    -   Esse endpoint retorna uma lista de datas de lançamento por país, junto com a classificação indicativa (`certification`) de cada versão do filme.

    --- 

2. Realiza a requisição HTTP:

    ```python 
        res = requests.get(url)
        res.raise_for_status()
    ```

    ---

3. Filtra os dados por país:

    ```python 
        if item['iso_3166_1'] == pais:
    ```

    ---

4. Tenta retornar a certificação:
    ```python 
        cert = release.get('certification')
        if cert:
            return cert 
    ```
    -   Retorna a primeira certificação encontrada com valor não vazio.

    ---

5.  Tratamento de casos especiais:
-   Se o país não estiver na lista → retorna "`Indisponível`".
-   Se estiver, mas não tiver classificação → retorna "`Não classificado`".
-   Se houver erro na requisição → retorna "`Erro`".


---
<br>



## ✅ Rodar o Lambda

Agora vamos finalmente executar o código no AWS Lambda.

Abra o AWS Lambda, selecione a sua função que você criou, procure por `Code` no menu ou role para baixo até encontrar a seção correta.

Assim que encontrar, cole o código, depois clique em `Deploy` (ou pressione `Ctrl + Shift + U`). Em seguida, clique em `Test` (ou `Ctrl + Shift + I`). Confirme a criação do teste e aguarde a resposta.

> ⚠️ OBS: Pode dar erro inicialmente, pois ainda não configuramos o Lambda corretamente.

---

### ⚙️ Configurar o Lambda

#### 1. Aumentar timeout e memória

Acesse: `Configuration > General configuration`.

- Aumente o **timeout** (coloquei 5 min).
- Aumente a **memória** se necessário (caso ocorra erro de limite).
- Salve as alterações.

![img-cfg-timeout](../Evidencias/Desafio/etapa_2/cfg_timeout.png)

---

#### 2. Configurar permissões (IAM)

Acesse: `Configuration > Permissions` e clique no link da `Role name`. Isso abrirá o painel do IAM.

![img-cfg-timeout](../Evidencias/Desafio/etapa_2/cfg_iam.png)

No painel do IAM:

- Vá em `Permissions policies`.
- Clique em `Add permissions`.
- Selecione as seguintes políticas:

  1. `AWSLambdaBasicExecutionRole`
  2. `LambdaAccessFilmesS3Restrito`
  3. *(Repetido)* `AWSLambdaBasicExecutionRole`

---

#### 3. Adicionar política ao bucket S3

Entre no bucket no console do S3, vá até a aba `Permissions`, selecione `Bucket Policy` e clique em `Edit`.

Cole o seguinte código:

    ```json
    {
    "Version": "2012-10-17",
    "Statement": [
        {
        "Sid": "AllowGetAndPutOnly",
        "Effect": "Allow",
        "Action": [
            "s3:GetObject",
            "s3:PutObject"
        ],
        "Resource": "arn:aws:s3:::bk-desafio-filmes.series/*"
        }
    ]
    }
    ```

    Salve tudo após colar a política.

    ---
    <br>

4. Criar e adicionar a camada (layer)

Como a Lambda não suporta bibliotecas como pandas, requests e boto3 por padrão, foi necessário criar uma layer personalizada.

Passos:
1. Criar uma imagem Docker com as dependências e extrair os pacotes
    Dockerfile
    ```python 
        FROM  amazonlinux:2023

        RUN yum update -y

        RUN yum install -y python3-pip zip

        RUN yum -y clean all 
    ``` 

    Agora build a image: docker build -t nome_img .
    Agora extraia os pacotes: docker run --rm -v $(pwd):/output lambda-layer cp /asset/layer.zip /output

3. Fazer upload do .zip para a AWS via S3.

4. Criar a Layer no console AWS a partir do arquivo.

5. Associar a Layer à função Lambda.

    Em Code, role até o fim da tela e adicione a layer criada:

    ![img-add_layer](../Evidencias/Desafio/etapa_2/add_layer_lambda.png)


    ---
    <br>

### ▶️ Rodar o código

Após tudo configurado, executei o código novamente e obtive sucesso.

As imagens a seguir comprovam isso:

![01](../Evidencias/Desafio/etapa_2/executando_lambda_1.png)

---
<br>

![02](../Evidencias/Desafio/etapa_2/executando_lambda_2.png)

---
<br>


![03](../Evidencias/Desafio/etapa_2/executando_lambda_3.png)

---
<br>


![04](../Evidencias/Desafio/etapa_2/executando_lambda_4.0.png)

---
<br>


![04.1](../Evidencias/Desafio/etapa_2/executando_lambda_4.1.png)

---
<br>



![04.2](../Evidencias/Desafio/etapa_2/executando_lambda_4.2.png)

---
<br>


<a id="conclusao"></a>

---

### ✅ ✅ Conclusão

Este desafio reforçou minhas habilidades práticas no uso das bibliotecas do Python, criação de layers para AWS Lambda, e manipulação de dados com Pandas + Jupyter.

Principais aprendizados:

-   Como criar buckets e fazer upload de arquivos para a nuvem (S3).
-   Como consumir dados diretamente do S3, eliminando a dependência de arquivos locais.
-   Aplicação de transformações nos dados, como filtros, agregações, manipulação de strings, datas e tipos.
-   Exportação automática dos resultados (dados e gráficos) diretamente para a nuvem.
-   Configuração dos serviços AWS: Lambda, S3 e IAM.
-   Este projeto simula uma etapa comum no mercado de dados, onde profissionais trabalham diretamente com dados na nuvem, realizam processamento e entregam os resultados em ambiente cloud.
-   Também reforçou conceitos importantes como organização de projetos, versionamento de arquivos, boas práticas em Python e segurança no uso de credenciais com variáveis de ambiente.









