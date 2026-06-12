
### Pré-requisitos

-   Ter executado os Laboratórios de S3 e Athena.
-   Ter o software Docker instalado em sua máquina.

1. <u> **Etapa 1: Criar a função do Lambda** </u>

    1. No console do AWS Lambda, selecione Criar uma função ou exibida a página Lambda > Funções.

        -   Selecione   -> Author from Scratch
        -   defina o nome em -> Functon Name
        -   em **Runtime** defina -> Python 3.9
        -   Create

        ---

    <br>
    
2. <u> **Etapa 2: Construir o codigo** </u>
        
    -   Sera redirecionado para -> Editor de funções do console. (OBS: por padrão sera criado um arquivo chamado -> labda_function.py)

    ``` python
    import json
    
    def lambda_handler(event, context):
        # TODO implement
        return {
            'statusCode': 200,
            'body': json.dumps('Hello from Lambda!')
        }
    ```

    ---

    <br>

    -   Substitua # `TODO implement` pelo cod que acessa o S3 e utiliza as bibliotecas

    ```python
    import json
    import pandas
    import boto3
    
    
    def lambda_handler(event, context):
        s3_client = boto3.client('s3')
    
        bucket_name = '<coloque aqui o nome do seu bucket>'
        s3_file_name = 'dados/nomes.csv'
        objeto = s3_client.get_object(Bucket=bucket_name, Key=s3_file_name)
        df=pandas.read_csv(objeto['Body'], sep=',')
        rows = len(df.axes[0])
    
        return {
            'statusCode': 200,
            'body': f"Este arquivo tem {rows} linhas"
        }
    ```

    ---

    <br>

    -   Agora execute **Deploy** (salva alterações)

    -   Realize os testes clicando em -> Test

    `Sobre o exemplo assima:` Ao executar, o erro abaixo deve ser exibido.

    ```python
    Response
    {
    "errorMessage": "Unable to import module 'lambda_function': No module named 'pandas'",
    "errorType": "Runtime.ImportModuleError",
    "requestId": "bd3ea45f-167d-420a-a926-0b6bd9634abe",
    "stackTrace": []
    }
    ```

    Este erro ocorre pois o serviço AWS Lambda não possui a biblioteca pandas. Precisamos de uma layer para importar estas bibliotecas necessárias a nossa Lambda.

    ---

    <br>

3. <u> **Etapa 3: Criar uma Layer** </u>

    Um modo conveniente de empacotar bibliotecas e outras dependências que você pode usar com suas funções Lambda. O uso de camadas reduz o tamanho dos arquivos de implantação carregados e acelera a implantação do código.

    Quando você inclui uma camada em uma função lambda, o conteúdo é extraído para o diretório /opt no ambiente de execução

    É possível criar camadas usando o console da Lambda, a API do AWS Lambda, CloudFormation, ou AWS Serverless Application Model (AWS SAM).

    <br>

    1. `Criar Layer`

        -   Criar um <u> Dockerfile </u> e cfg ele. Ex:

            ```dockerfile
            FROM amazonlinux:2023
            RUN yum update -y
            RUN yum install -y \
                python3-pip \
                zip
            RUN yum -y clean all
            ```

        -   Criar a img

            ```dockerfile
            docker build -t amazonlinuxpython39 .
            ```

        -   Acessarmos o shell do container

            ```dockerfile
                docker run -it amazonlinuxpython39 bash
            ```

        -   Criar a pasta que receberá as bibliotecas necessárias para a layer que criaremos.

            `!!Importante!! -> As bibliotecas devem estar dentro de uma pasta chamada python.` 

            comando para executar no prompt:
            ```cmd
            cd ~
            mkdir layer_dir
            cd layer_dir/
            mkdir python
            cd python/
            pwd
            ```
            No final você estará com a estrutura de diretórios assim: /root/layer_dir/python

        -   Instalar as bibliotecas e as dependencias

            ``` cmd 
            pip3 install pandas -t 
            ```

        <br>

        Se você navegar para a pasta python, deverá ver as bibliotecas instaladas. Agora, de volta ao layer_dir, vamos compactar o diretório python


        -   Compacte todos os arquivos(.zip), certifique-se que você está no diretório correto. EX: /root/layer_dir

        ``` cmd
        cd ..
        zip -r minha-camada-pandas.zip .
        ```

        -   Copiar o zip do Container para a máquina local ( Para isso descubra o ID do container (docker container ls) )

        ``` cmd
        docker cp <id do container>:/root/layer_dir/minha-camada-pandas.zip ./
        ```

    <br>

    De acordo com a AWS, se a camada possuir mais do que 10 MB, o ideal é fazer via S3. Então faça upload do arquivo minha-camada-pandas.zip para um bucket S3.

    -   Retorne para o serviço AWS Lambda e no painel lateral, selecione Camadas

    -   Clique no botão Criar uma camada

    -   Dê o nome de PandasLayer, escolha a opção **Fazer upload de um arquivo do Amazon S3**
        -   Em outra aba retorne ao S3, localize o arquivo minha-camada-pandas.zip
        -   copie a URL de objeto
        -   Retornando para a aba de criação da camada, cole a URL em Link da URL do Amazon S3

    -   Escolha x86_64 em Arquiteturas compatíveis, em Tempos de execução compatíveis escolha Python 3.9

    -   Clique em Criar

    ---

    <br>

4. <u> **Etapa 4: Utilizando a Layer** </u>

    -   No menu, escolha <u>Função</u> e localize a função Lambda criada na Etapa 1

    -   Localize o ícone <u>Layers</u> e clique nele ou vá até o rodapé da Lambda até a seção <u>nomeada de Camadas</u>

    -   Clique em <u>Adicionar uma camada</u>

    -   Escolha <u>Custom Layers</u>  localize a camada e a versão criada na etapa anterior.

    -   Clique em Adicionar

    -   Agora execute novamente o código criado com o Test definido anteriormente. Deve ser retornado algo assim no Response:

        ```json
            {
            "statusCode": 200,
            "body": "Este arquivo tem 1825433 linhas"
            }
        ```

    > Dica: Provavelmente será necessário aumentar o tempo limite e o tamanho da memória da Lambda