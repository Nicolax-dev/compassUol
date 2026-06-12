from dotenv import load_dotenv
import os
import boto3
import logging
from botocore.exceptions import ClientError
import re
from datetime import datetime


# Carregando .env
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



# Criando o Cliente
try: 
    s3 = boto3.client(
        's3',
        aws_access_key_id=aws_access_key_id,
        aws_secret_access_key=aws_secret_access_key,
        aws_session_token=aws_session_token,
        region_name=aws_region
    )
    print(f'✔ Sucesso ao criar Cliente s3\n')
except Exception as e:
    print(f'\n ❌ Erro ao criar o Cliente s3: \n {e}')



# Criando o Bucket
def is_valid_bucket_name(name):
    return re.match(r'^[a-z0-9.-]{3,63}$', name) is not None

def create_bucket(s3_client, bucket_name, region=None):
    if region is None:
        region = os.getenv('AWS_DEFAULT_REGION', 'us-east-1')

    # Força a crianção somente na us-east-1
    if region != 'us-east-1':
        print(f'❌ Erro: criação de bucket só é permitida na região us-east-1, você passou: "{region}"')
        return False
    
    try:
        s3_client.create_bucket(Bucket=bucket_name)
        print(f'✅ Bucket "{bucket_name}" criado com sucesso na região us-east-1!')
        return True
    
    except ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == 'BucketAlreadyOwnedByYou':
            print(f'⚠️ Bucket "{bucket_name}" já existe e pertence a você.')
            return True
        else:
            logging.error(e)
            print(f'❌ Erro ao criar o bucket: {e}')
            return False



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






