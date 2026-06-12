import pandas as pd
import matplotlib.pyplot as plt

# Validaçãopara abrir o arquivo
try:
    df = pd.read_csv('/volume/csv_limpo.csv')
    print('Arquivo carregado com sucesso!!')
except FileNotFoundError:
    print('ERRO: arquivo "concert_tours_by_women    .csv" nao foi lido corratamente.')
    print("Verifique se:")
    print("- O arquivo está no mesmo diretório do seu script")
    print("- O nome do arquivo está correto (incluindo a extensão .csv)")
    exit()

# Q1 -> artista que mais aparece na lista e a maior media de faturamento bruto (Actual Gross).
def def_q1(df):
    qtd_art = df['Artist'].value_counts()
    
    # Passo 2: Pega o artista mais frequente (ou top N se houver empate)
    max_aparicoes = qtd_art.max()
    art_max_frequente = qtd_art[qtd_art == max_aparicoes].index.tolist()
    
    # Passo 3: Quem tem a maior média de faturamento
    media_fatu= df.groupby('Artist')['Actual gross'].mean()
    max_media_fatu = media_fatu.max()

    # Cria a string formatada
    output_text = f""" 
    |{'='*60}
    |               ____ Pergunta Q1 ____
    |   Artista que mais aparece na lista e 
    |   a maior media de faturamento bruto (Actual Gross);
    |{'_'*60}
    |                   Resultado Q1
    |{'_'*60}
    |   O artista que mais aparece: {art_max_frequente}
    |   Teve {int(max_aparicoes)} aparições
    |{'-'*60}
    |   A maior média faturamento foi de: {f"${max_media_fatu:,.1f}"}
    |{'='*60}
    """

    return output_text


res_q1 = def_q1(df)


# Q2 -> Das turnês que aconteceram dentro de 1 ano, qual a turne com a maior media de faturamento bruto (Avere gross)?
def def_q2(df):
    turne = df[(df['End Year'] == df['Start Year']) ]

    
    # Verificar se há dados após o filtro
    if turne.empty:
        return "Nenhuma turnê encontrada com duração de 1 ano ou menos"
    
    # Encontrar a turnê com maior média de faturamento Bruto
    tur_max_fatu = turne.loc[turne['Average gross'].idxmax()]

    # Cria a string formatada
    output_text = f""" 
    |{'='*60}
    |               ____ Pergunta Q2 ____
    |   Das turnês que aconteceram dentro de 1 ano, qual a turne 
    |   com a maior media de faturamento bruto (Avere gross)?
    |{'_'*60}
    |             Resultado Q2
    |{'_'*60}
    |    Artista: {tur_max_fatu['Artist']},
    |    Ano de comeco: {int(tur_max_fatu['Start Year'])},
    |    Ano termino: {int(tur_max_fatu['End Year'])},
    |    Faturramento bruto: {f"${tur_max_fatu['Average gross']:,.1f}"}
    |{'='*60}
    """

    return output_text

res_q2 = def_q2(df)


# Q3:
#   Quais são as 3 turnes que possuem o show (unitario) mais lucrativo ? 
#   Cite também o nome de cada artista e o valor por show. Utilize a coluna "Adjusted gross (in 2022 dollars)".
#   Caso necessário, crie uma coluna nova para essa conta.

def def_q3(df):
    def extrair_show_unit(df):
        show_unit = df['Adjustedgross (in 2022 dollars)'] / df['Shows'] 
        return show_unit

    df['Show unit'] = extrair_show_unit(df)
    df['Show unit'] = df['Show unit'].round(1)

    colunas_desejadas = [
        'Rank',
        'Actual gross',
        'Adjustedgross (in 2022 dollars)',
        'Artist',
        'Tour title',
        'Shows',
        'Show unit',
        'Average gross',
        'Start Year',
        'End Year'
    ]

    new_df = df[colunas_desejadas]

    #Passo 2 ->  Quais são as 3 turnes que possuem o show (unitario) mais lucrativo ? 
    def def_valor_show(new_df ):
        top_3_turnes = new_df[['Tour title', 'Show unit']].sort_values(by='Show unit', ascending=False).head(3)
        return top_3_turnes
    
    tur_valor_show = def_valor_show(new_df )

    #Passo 3 -> Cite também o nome de cada artista e o valor por show. Utilize a coluna "Adjusted gross (in 2022 dollars)".
    def def_pass_3(new_df):
        top_3 = new_df[['Artist', 'Tour title', 'Show unit']].sort_values(by='Show unit', ascending=False).head(3)
        return top_3

    res_pass_3 = def_pass_3(new_df)



    tur_str = tur_valor_show[['Tour title']].to_string(index=False, header=False).replace('\n', '\n    |        ')
    res_pass_3_str = res_pass_3[['Artist', 'Show unit']]\
                .apply(lambda x: f"{x['Artist']} - ${x['Show unit']:,.1f}", axis=1)\
                .to_string(index=False, header=False).replace('\n', '\n    |        ')

    # Cria a string formatada
    output_text = f""" 
    |{'='*60}
    |               ____ Pergunta Q3 ____
    |   Quais são as 3 turnes que possuem o show (unitario) mais lucrativo ? 
    |   Cite também o nome de cada artista e o valor por show. Utilize a coluna "Adjusted gross (in 2022 dollars)".
    |   Caso necessário, crie uma coluna nova para essa conta.
    |{'_'*60}
    |             Resultado Q3
    |{'_'*60}
    |    Quais são as 3 turnes que possuem o show (unitario) mais lucrativo ?
    |    resposta:
    |        {tur_str}
    |{'-'*60}
    |    Cite também o nome de cada artista e o valor por show.
    |    resposta:
    |    {res_pass_3_str}
    |{'='*60}
    """
    # O axis=1 indica que a função lambda deve ser aplicada linha por linha (não por coluna).

  
    return output_text

res_q3 = def_q3(df)

#Q4:
#   Para a artista que mais aparece na lista e que tenha que tenha o maior somatorio de faturamento bruto, Crie:
#   -   um grafico de linhas que mostra o (faturamento por ano da turne (use a coluna Start Year). *** Apenas os anos com turnes ***

def def_q4(df):
    def achando_artista(df):
        # Passo 1: Contar as aparições de cada artista
        qtd_art = df['Artist'].value_counts()
        
        # Passo 2: Pega o artista mais frequente (ou top N se houver empate)
        max_aparicoes = qtd_art.max()
        art_max_frequente = qtd_art[qtd_art == max_aparicoes].index.tolist()
        
        # Passo 3: Entre os mais frequentes, quem tem a maior somatoria de faturamento
        soma_fatu= df.groupby('Artist')['Actual gross'].sum()
        
        # Filtra apenas os artistas mais frequentes e pega o de maior média
        art_escolhido = soma_fatu[art_max_frequente].idxmax()
        maior_faturamento = soma_fatu[art_escolhido] 
        
        # Resultado
        resultado = {
            "Artista": art_escolhido,
            "Total de aparições": int(max_aparicoes), 
            "Soma do faturamento": f"${maior_faturamento:,.1f}"
        }
        return resultado

    artista_info = achando_artista(df)
    
    def gerar_grafico(artista_info):

        artista_nome = artista_info["Artista"]

        # Copiar apenas as turnês da artista
        df_taylor = df[df["Artist"] == artista_nome].copy()

        # Plotar gráfico 
        plt.figure(figsize=(10,6))
        plt.plot(df_taylor.index, df_taylor.values, marker='o', color='purple')
        plt.title(f"Faturamento Bruto por Ano de Atividade das Turnês - {artista_nome}")
        plt.xlabel("Ano")
        plt.ylabel("Faturamento (US$) \n(em milhões de dólares)")
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()

        # Salvar gráfico em arquivo PNG
        try:
            plt.savefig("/volume/Q4.png")  # salva no diretório atual
            plt.close()
            print('Grafico gerado e salvo com sucesso!!')
        except Exception as e:
            print(f"ERRO: Erro ao exportar o gráfico!! Detalhes: {e}")
    
    gerar_grafico(artista_info)
    

#Q5 -> faça um grafico de colunas mostrando as 5 artistas com mais show na lista.    

def def_q5(df):
    
    qtd_show_artista = df.groupby('Artist')['Shows'].sum()
    qtd_show = qtd_show_artista.sort_values(ascending=False).head(5)

    def gerar_grafico(qtd_show):
        # Plotar gráfico de barras
        plt.figure(figsize=(12,6))
        plt.bar(qtd_show.index, qtd_show.values, color='teal')
        plt.title("Quantidade de Shows por Artista")
        plt.xlabel("Artista")
        plt.ylabel("Quantidade de Shows")
        plt.xticks(rotation=45, ha='right')  # Rotacionar nomes para não sobrepor
        plt.grid(axis='y', linestyle='--', alpha=0.6)
        plt.tight_layout()
        

        # Salvar gráfico em arquivo PNG
        try:
            plt.savefig("/volume/Q5.png")  # salva no diretório atual
            plt.close()
            print('Grafico gerado e salvo com sucesso!!')
        except Exception as e:
            print(f"ERRO: Erro ao exportar o gráfico!! Detalhes: {e}")
    
    gerar_grafico(qtd_show)


# Exporta para um arquivo txt
try:
    with open('/volume/respostas.txt', 'w', encoding='utf-8') as file:
        file.write(res_q1)
        print("Q1 esportado com sucesso")

        file.write(res_q2)
        print("Q2 esportado com sucesso")

        file.write(res_q3)
        print("Q3 esportado com sucesso")

except Exception as e:
    print(f" ERRO: Ocorreu um erro ao salvar o arquivo: {e}")

# Inicia a Q4
try:
    print('Q4 cahamada e iniciada com sucesso!!')
    def_q4(df)
except Exception as e:
    print(f"\nERRO: Def_Q4 nao foi executada !! Detalhes: {e}")

# Inicia a Q5
try:
    print('Q5 cahamada e iniciada com sucesso!!')
    def_q5(df)
except Exception as e:
    print(f"\nERRO: Def_Q5 nao foi executada !! Detalhes: {e}")


