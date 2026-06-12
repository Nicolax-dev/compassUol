Fazer:

1. Analise o arquivo descobrindo o nome e o tipo de dado de cada coluna (criar essa consultas)

2. Criar um banco de dados denominado `meubanco`, insira a instrução `CREATE DATABASE`

3. Elabore a query para criar a tabela no banco de dados que você criou.

4. Nas Layer ->

    Compacte todos esses arquivos em um arquivo chamado minha-camada-pandas.zip. Certifique-se que você está no diretório /root/layer_dir

    Dica: Provavelmente será necessário aumentar o tempo limite e o tamanho da memória da Lambda



Alguns itens a observar para a atividade: 

-   Definimos todos os campos no conjunto de dados e demos a eles um tipo apropriado.

-   Informamos ao Athena para usar o analisador LazySimpleSerDe CSV. Usamos esse analisador porque ele permite valores nulos para números. Ele não suporta valores entre aspas.

-   Informamos ao analisador que os campos são delimitados por vírgulas e que a primeira linha contém nomes de campos que podem ser ignorados.

-   Especificamos o local do arquivo CSV. Precisamos apenas fornecer a pasta, não o arquivo em si.

-   Teste os dados com a seguinte consulta, substituindo o nome dos campos, banco de dados e tabela pelos nomes que você criou anteriormente:

-   select nome from nomedobanco.nomedatabela where ano = 1999 order by total limit 15;
Crie uma consulta que lista os 3 nomes mais usados em cada década desde o 1950 até hoje.

<br>

# Lab WAS Athena

O Amazon Athena é um serviço de consulta interativa, que permite rodar consultas SQL diretamente sobre dados armazenados no Amazon S3, sem precisar criar ou gerenciar servidores ou bancos de dados.

✔️ É um serviço serverless (sem servidor): você não precisa se preocupar com infraestrutura.

### `Pré-qequisitos`

-   Ter executado o laboratorio AWS S3


1. <u> **Configuração Athena** </u>

    1. Verificar se o arquivo para as pesquisas esta no bucket

    2. Criar uma pasta no Bucket chamada `queries`. (Aqui fica as queris que o athena executa)

    3. Acesse o Athena e clique em <u>Explore the Query Editor</u>

    4. No Athena, escolha <u>View Settings</u> (cfg um local para as consultas no AWS S3)

    5. Em <u>Manege settings</u>, faça um desse 2 procedimentos:
        -   Em -> Query result location, incira o caminho para o bucket (add prefixo -> s3://aponte para pasta das queries)
        -   Escolha Browser S3, selecione o bucket que vc criou.

    6. Save

    7. Selecione <u>Editor</u> para alterar para a pasta de consultas.

2. <u> **Criar um Banco de Dados** </u>

    À direita do painel de navegação, você pode usar o editor de consultas do Athena para inserir e executar as consultas e instruções.

    Para criar um banco de dados denominado `meubanco`, insira a instrução `CREATE DATABASE`

    ``` sql
        CREATE DATABASE meubanco
    ```

    Selecione Run (Executar) ou pressione Ctrl+ENTER.


3. <u> **Criar uma tabela** </u>

    A tabela criada será baseada nos dados de log de exemplo do Amazon CloudFront,no local:
    -   s3://athena-examples-myregion/cloudfront/plaintext/

    Em que myregion é a sua Região da AWS atual.

    ``` sql
    CREATE EXTERNAL TABLE IF NOT EXISTS data.cloudfront_logs (
    `Date` DATE,
    Time STRING,
    Location STRING,
    Bytes INT,
    RequestIP STRING,
    Method STRING,
    Host STRING,
    Uri STRING,
    Status INT,
    Referrer STRING,
    ClientInfo STRING
    ) 
    ROW FORMAT DELIMITED
    FIELDS TERMINATED BY '\t'
    LINES TERMINATED BY '\n'
    LOCATION 's3://athena-examples-my-region/cloudfront/plaintext/';
    ```

    --- 

    <br>

    Exemplo de <u>Tamplate de Estrutura de dados</u>, para executar uma query. 

    ```sql
    CREATE EXTERNAL TABLE IF NOT EXISTS <nome do banco de dados>.<nome da tabela> (
    <nome dos campos com o tipo de dados>
    )
    ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.lazy.LazySimpleSerDe'
    WITH SERDEPROPERTIES (
    'serialization.format' = ',',
    'field.delim' = ','
    )
    LOCATION <caminho do S3> 
    ``` 

    Escolha **Run**

    Se a importação for bem-sucedida, você verá uma mensagem verde Completed

    ---
