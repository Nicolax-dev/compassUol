### Lab AWS-S3

1. <u> **Como ciar um Bucket** </u>

    Pesquisar por S3 e ir para: Create bucket
    1. bucket name
    2. Colar a região (**US East (N. Virginia) us-east-1.**)
    3. click Create

2. <u> **Habilitar hospedagem de `Site Estático** </u>

    Em um bucket pode-se hospedar `Sites Staticos.` Configurando:
    1. Selecione o bucket 
    2. va em <u>Properties</u> 
    3. Static Website Hosting -> selecione `Edit`

        Ja na parte de edit, selecione:
        -   Use this bucket to host the website
        -   Static Website Hosting click em `Edit`
        -   Index Documente (coloque o **Nome** do documente que vai incerir. `OBS:` o nome tem que ser identico ao do arquivo que vai incerir.) 
        -   Erro document (Doc de erros personalisado)  
        -   Redirection rules (OPCIONAL: regras de relacionamento `avançados`) 
        -   Salve changes
    4. Em Static Website Hosting copie o **Endpoint** e cole na barra de navegação para  acessar o bucket
    
3. <u>  **configurações do Bloqueio de acesso público** </u>

    1. Editar as **configurações de acesso publico** (OPCIONAL, por padrão ja vem cfg como privado)
        
        Vá para <u>Permissions</u>, depois:
        -   <u>Block Plubc Access</u> (Bucket settings) va para `Edit`
            - Desmarque -> <u>Block All Public Access</u>
            - Salve changes

4. <u> **Adicionar política de bucket** </u>

    Controla quem pode Auterar e quem so pode "Ler".

    Vá para <u>Permissions</u>, depois:
    -   <u>Buctek Policy</u> escolha `Edit`
    -   Para conceder `acesso público de leitura ao site`, copie a política de bucket a seguir e cole-a no Bucket policy editor.

    ``` json 
    {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Sid": "PublicReadGetObject",
                "Effect": "Allow",
                "Principal": "*",
                "Action": [
                    "s3:GetObject"
                ],
                "Resource": [
                    "arn:aws:s3:::Bucket-Name/*"
                ]
            }
        ]
    }
    ```
    > Substitua, na seção`Resource`, o valor de Bucket-Name para o nome do seu bucket.

    - Salve Changes

5. <u> **Etapa 5: Configurar um Documento de índice** </u>

    1. Criar o arquivo .HTML `(atente-se para o atributo href do link, pois ele deverá apontar para o arquivo CSV)`

    ``` html
    <html xmlns="http://www.w3.org/1999/xhtml" >
    <head>
        <title>Home Page do meu WebSite - Tutorial de S3</title>
    </head>
    <body>
    <h1>Bem-vindo ao meu website</h1>
    <p>Agora hospedado em Amazon S3!</p>
    <a href="nome do arquivo CSV a ser baixado">Download CSV File</a> 
    </body>
    </html>
    ```
    2. Salve Changes
    3. para Incerir basta ir: S3 -> selecione o bucket -> Index Documente  -> upload (siga as instruções) -> Crie uma pasta chamada `dados` e, após, faça upload do conteúdo do site (arquivo CSV) para ela.
 
6. <u> **Configurar Documento de Erros** </u>

    1. Criar um arquivo chamado: `404.html`
    2. Salvar o aquivo localmente
    3. Para Incerir basta ir: S3 -> selecione o bucket -> Erro document -> upload (siga as instruções)

7. <u> **Testar o Endpoint do Site** </u>

    Va em S3 -> selecione o bucket -> Propeties -> procure Static Website Wosting -> Static website hosting


