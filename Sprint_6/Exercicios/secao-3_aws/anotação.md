
1. criar a `ROULE no IAM`
    - Na primeira etapa, Select trusted entity, escolha AWS Service e para Use Case, infome Glue. 
Clique em Next.

Add permissions:
-   AmazonS3FullAccess
-   AWSLakeFormationDataAdmin
-   AWSGlueConsoleFullAccess
-   CloudWatchFullAccess

---
<br>

2. Configurando sua conta para utilizar o AWS Glue

-   Acesse a página inicial do serviço AWS Glue. 
> Para que possamos utilizar o serviço com as permissões 
necessárias, devemos seguir o passo-a-passo disponível 

-   A partir da opção `“Set up roles and users”` no card `“Prepare your account for AWS Glue”`. 

No primeiro passo devemos indicar quais roles terão acesso ao serviço AWS Glue. Procure pela role
-   `“AWSGlueServiceRole-Lab4"` (essa foi criado no exemplo) em Choose roles e o adicione à lista, depois pressione Next. 

Por fim, marque a opção:
-   “Update the standard AWS Glue service role and set it as the default 
(recommended)” 
-   e finalize o processo, clicando em Next e depois Apply changes.

    ---
<br>

3.  Configurando as permissões no AWS Lake Formation

no console, clique na opção Databases, no menu à esquerda. Na sequência, clique no botão:
-    Create Database.

        ---
<br>

4. Criando novo job no AWS Glue

Após acessar a página inicial na console, busque pela opção `Visual ETL em ETL jobs` no menu à 
esquerda. 
-   Depois clique em Script editor.

Abrirá uma tela, selecione `Spark` em Engine e clique em `Create script`.

Vá em `Job details`, Essas serão as propriedades:  
-   Name: Corresponde ao nome do job. Informe job_aws_glue_lab_4; 
-   IAM Role: Informe AWSGlueServiceRole-Lab4; 
-   Type: Mantenha Spark.  
-   Glue version: Glue 3.0 
-   Language: Python 3  
-   Worker Type: Escolha G 1x, ou seja, opção com menos vCPUs e RAM. 
-   Opção Automatically scale the number of workers deve estar desmarcada. 
-   Requested number of workers: 2.  
-   Number of retries: 0.  
-   Job timeout (minutes): 5

> (demais opções permanecem iguais) 

Em Advanced properties, informe:  
-   Script filename: Defina o nome do seu script.  
-   Spark UI: Desmarque a opção.  

    > (demais opções permanecem iguais) 

-   Agora clique em Save.
    
    ---
    <br>

Os `parâmetros` são utilizados para tornar o código flexível, genérico. Este é sempre um ponto 
importante a considerar. Você pode criá-los na aba Job Details, opção Advanced Options, Job 
parameters. Eles devem iniciar com --.

-    --S3_INPUT_PATH: Indica nosso caminho da origem no S3 (incluir o nome do arquivo). 
-    --S3_TARGET_PATH: Indica nosso caminho de destino no S3.  


#### 4.1  Eliminando execuções de jobs  
-   acesse a opção Job run monitoring 

O processo é simples:
-   escolher a execução e ir até o botão `Actions`, opção `Stop run`. 

    --- 
    <br>

5. Criando crawler 

Crawlers são mecanismos que podemos utilizar para monitorar nosso armazenamento de dados de 
modo a criar/atualizar metadados no catálogo do Glue de forma automática. 

No console, acesse o serviço AWS Glue. 

Na página do serviço, escolha a opção Crawlers no menu à esquerda. Na sequência, `clique no botão Create. `


• No primeiro passo de criação do Crawler, informe FrequenciaRegistroNomesCrawler no 
`campo Name`. Clique em Next. 



• Em Choose data sources and classifiers, `devemos informar o caminho` do S3 a ser 
monitorado. Para Is your data already mapped to Glue tables?, informe Not yet. E, na 
sequência, clique em Add a data source.  



• Na tela aberta, em Data source, certifique que esteja S3. Em Location of S3 data, informe In 
this account. Finalmente, no campo S3 path, informe o caminho s3:///labglue/frequencia_registro_nomes_eua/ , `lembrando de substituir pelo utilizado anteriormente. `



• Na etapa Configure security settings informe a role AWSGlueServiceRole-Lab4 no campo 
Existing IAM role. Avance clicando em Next.  



• Em Set output and scheduling, no campo Target database, informe glue-lab. Em Crawler 
schedule, no campo Frequency, defina On Demand. Clique em Next. 


• Avance e finalize o processo de criação clicando em Create Crawler. Crawler criado, agora 
vamos executá-lo. 


Na tela inicial (Crawlers), selecione FrequenciaRegistroNomesCrawler e clique em Run. 
> A execução pode levar alguns segundos e você pode acompanhar o resultado na própria tela em que está.  
Se a execução for bem-sucedida, uma nova tabela, de nome frequencia_registro_nomes_eua será 
`criada na base glue-lab.` Você pode vê-la por meio do Glue Catalog e no Athena.  

Um jeito de testar é no Glue, clique em Tables  na esquerda, e depois Table data e depois Proceed. 
Abrirará o Athena com a o comando SQL já criado para fazer um Select. 
  