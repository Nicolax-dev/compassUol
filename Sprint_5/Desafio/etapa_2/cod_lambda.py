# imports 
import os
import io
import json
import time
import requests
import boto3
import pandas as pd
from datetime import datetime

def lambda_handler(event, context):
    # Carregando API_KEY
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

    # Funções auxiliares
    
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

    def get_omdb_data(imdb_id):
        url = f"{url_omdb_base}/?i={imdb_id}&apikey={omdb_key_api}"
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        return {}

    def exportar_json_limitado(dados, caminho_arquivo, limite_mb=10):
        try:
            json_str = json.dumps(dados, indent=2, ensure_ascii=False)
            tamanho_bytes = len(json_str.encode('utf-8'))
            limite_bytes = limite_mb * 1024 * 1024
            
            if tamanho_bytes <= limite_bytes:
                with open(caminho_arquivo, 'w', encoding='utf-8') as f:
                    f.write(json_str)
                print(f"✅ Exportado: {caminho_arquivo} ({round(tamanho_bytes/1024/1024, 2)} MB)")
            else:
                print(f"⚠️ Arquivo NÃO exportado: {round(tamanho_bytes/1024/1024, 2)} MB excede o limite de {limite_mb} MB")
        except Exception as e:
            print(f"❌ Erro ao exportar JSON: {e}")

    def buscar_por_titulo_tmdb(titulo, api_key):
        url_search = f"https://api.themoviedb.org/3/search/movie?api_key={api_key}&query={titulo}&language=pt-BR"
        response = requests.get(url_search)
        response.raise_for_status()
        resultados = response.json().get('results', [])
        if resultados:
            return resultados[0]
        return None

    def ler_csv_s3(bucket, key, sep=';', encoding='latin1'):
        s3_client = boto3.client('s3')
        response = s3_client.get_object(Bucket=bucket, Key=key)
        conteudo = response['Body'].read().decode(encoding)
        return pd.read_csv(io.StringIO(conteudo), sep=sep)

    def upload_files(file_path, bucket_name, camada, origem, formato, especificacao):
        try:
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"Arquivo {file_path} não encontrado.")

            hoje = datetime.today()
            ano = hoje.strftime('%Y')
            mes = hoje.strftime('%m')
            dia = hoje.strftime('%d')

            nome_arquivo = os.path.basename(file_path)
            object_name = f"{camada}/{origem}/{formato}/{especificacao}/{ano}/{mes}/{dia}/{nome_arquivo}"

            s3_client.upload_file(file_path, bucket_name, object_name)

            print(f"\n✔ Upload concluído com sucesso.")
            print(f"📦 Bucket: {bucket_name}")
            print(f"📁 Caminho: {object_name}")
        except Exception as e:
            print(f"❌ Ocorreu um erro no upload: {e}")

    bucket_name = 'bk-desafio-filmes-series'
    caminho_csv = 'Processed/Local/CSV/MovieCatalog/2025/06/13/filmes_selecionados.csv'
    df_filmes = ler_csv_s3(bucket_name, caminho_csv)

    filmes_tmdb = []
    filmes_omdb = []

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


