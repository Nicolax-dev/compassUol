import os
import io
import json 
import time
import requests
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv



def lambda_handler(event, context):

    # Carregando API KEYS e URLs

    try:
        # Carrega .env localmente (não na Lambda)
        if not os.getenv('AWS_EXECUTION_ENV'):
            load_dotenv()   
        tmdb_key_api = os.getenv('API_KEY_TMDB')
        omdb_key_api = os.getenv('API_KEY_OMDB')
        print("✔ Status das chaves API:")
        print(f"TMDB: {'✅ Carregada' if tmdb_key_api else '❌ Não encontrada'}")
        print(f"OMDB: {'✅ Carregada' if omdb_key_api else '❌ Não encontrada'}")

        url_tmdb_base = os.getenv('URL_TMDB_BASE', 'https://api.themoviedb.org/3')
        url_omdb_base = os.getenv('URL_OMDB_BASE', 'http://www.omdbapi.com')
        print("✔ Status das url API:")
        print(f"TMDB: {'✅ Carregada' if url_tmdb_base else '❌ Não encontrada'}")
        print(f"OMDB: {'✅ Carregada' if url_omdb_base else '❌ Não encontrada'}")

    except Exception as e:
        print(f'\n❌ Erro ao carregar variáveis: {e}')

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
        return response.json()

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

    # Para ler CSV local (ajuste o caminho do seu arquivo CSV local)
    def ler_csv_local(caminho, sep=';', encoding='latin1'):
        return pd.read_csv(caminho, sep=sep, encoding=encoding)

    caminho_csv_local = 'D:/Progamas/CompassUol/Sprint_5/Desafio/data/csv/filmes_selecionados.csv' 
    df_filmes = ler_csv_local(caminho_csv_local)

    filmes_tmdb = []
    filmes_omdb = []

    for index, row in df_filmes.iterrows():
        print(f"Processando filme {index + 1} de {len(df_filmes)}: {row.get('tituloOriginal', 'Sem título')}")

        imdb_id = str(row.get('idIMDB') or row.get('id')).strip()
        titulo_csv = row['tituloOriginal']
        if not imdb_id or imdb_id.lower() == 'nan':
            print(f"⚠️ IMDb ID ausente para '{titulo_csv}', pulando.")
            continue

        try:
            url_find = f"{url_tmdb_base}/find/{imdb_id}?api_key={tmdb_key_api}&external_source=imdb_id"
            res_find = requests.get(url_find)
            res_find.raise_for_status()
            movie_results = res_find.json().get('movie_results', [])

            if not movie_results:
                fallback = buscar_por_titulo_tmdb(titulo_csv, tmdb_key_api)
                if fallback:
                    id_tmdb = fallback['id']
                    url_details = f"https://api.themoviedb.org/3/movie/{id_tmdb}?api_key={tmdb_key_api}&language=pt-BR"
                    res_details = requests.get(url_details)
                    res_details.raise_for_status()
                    movie = res_details.json()
                else:
                    print(f"❌ Filme não encontrado no TMDB: {titulo_csv} (IMDb: {imdb_id})")
                    continue
            else:
                id_tmdb = movie_results[0]['id']
                url_details = f"https://api.themoviedb.org/3/movie/{id_tmdb}?api_key={tmdb_key_api}&language=pt-BR"
                res_details = requests.get(url_details)
                res_details.raise_for_status()
                movie = res_details.json()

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
                'Certificacao_US': certificacao_us
            }
            filmes_tmdb.append(tmdb_data)

            omdb_data = get_omdb_data(imdb_id)
            omdb_info = {
                'ID_IMDb': imdb_id,
                'Titulo_CSV': titulo_csv,
                'Titulo_OMDB': omdb_data.get('Title'),
                'Ano': omdb_data.get('Year'),
                'Classificacao_Indicativa': omdb_data.get('Rated'),
                'Lancamento': omdb_data.get('Released'),
                'Duracao_OMDB': omdb_data.get('Runtime'),
                'Genero_OMDB': omdb_data.get('Genre'),
                'Diretor': omdb_data.get('Director'),
                'Roteiristas': omdb_data.get('Writer'),
                'Atores': omdb_data.get('Actors'),
                'Idioma_OMDB': omdb_data.get('Language'),
                'Pais_OMDB': omdb_data.get('Country'),
                'Sinopse_OMDB': omdb_data.get('Plot'),
                'Premios': omdb_data.get('Awards'),
                'Poster_OMDB': omdb_data.get('Poster'),
                'Classificacao_IMDb': omdb_data.get('imdbRating'),
                'Votos_IMDb': omdb_data.get('imdbVotes'),
                'Metascore': omdb_data.get('Metascore'),
                'RottenTomatoes': next((r['Value'] for r in omdb_data.get('Ratings', []) if r['Source'] == 'Rotten Tomatoes'), None),
                'Tipo': omdb_data.get('Type'),
                'Lancamento_DVD': omdb_data.get('DVD'),
                'Bilheteria_BoxOffice': omdb_data.get('BoxOffice'),
                'Produtora_OMDB': omdb_data.get('Production'),
                'Website_OMDB': omdb_data.get('Website')
            }
            filmes_omdb.append(omdb_info)

            time.sleep(0.1)
        except Exception as e:
            print(f"⚠️ Erro com '{titulo_csv}' ({imdb_id}): {str(e)}")
            continue

    # Pasta local para salvar arquivos JSON
    # pasta_local = '/home/nicolas/my-projects/CompassUol/Sprint_5/Desafio/Data/dados_testes'
    pasta_local = 'D:/Progamas/CompassUol/Sprint_5/Desafio/data/dados_testes_locais'

    os.makedirs(pasta_local, exist_ok=True)

    caminho_tmdb = os.path.join(pasta_local, 'dados_filmes_tmdb.json')
    caminho_omdb = os.path.join(pasta_local, 'dados_filmes_omdb.json')

    exportar_json_limitado(filmes_tmdb, caminho_tmdb, limite_mb=10)
    exportar_json_limitado(filmes_omdb, caminho_omdb, limite_mb=10)

    print("\n✔ Arquivos salvos localmente com sucesso.")
    return {
        'statusCode': 200,
        'body': 'Processamento e exportação local finalizados com sucesso.'
    }

if __name__ == "__main__":
    resultado = lambda_handler({}, {})
    print(resultado)
