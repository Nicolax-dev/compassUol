import pandas as pd
import re



# Tenta carregar o CSV original
try:
    df = pd.read_csv("/volume/concert_tours_by_women.csv")
    print('Arquivo carregado com sucesso!')
except FileNotFoundError:
    print("Erro: Arquivo 'concert_tours_by_women.csv' nao foi encontrado.")
    exit()

# Funçao para limpar as colunas de valores
def limpar_moeda(coluna):
    return (
        coluna.astype(str)
        .str.replace(r'[^\d.]', '', regex=True)  # Remove tudo exceto dígitos e pontos
        .replace(r'\.+', '.', regex=True)       # Remove múltiplos pontos consecutivos
        .replace('', '0')                      
        .astype(float)                          
    )

# Limpeza das colunas de valores
df['Actual gross'] = limpar_moeda(df['Actual gross'])
df['Adjustedgross (in 2022 dollars)'] = limpar_moeda(df['Adjustedgross (in 2022 dollars)'])
df['Average gross'] = limpar_moeda(df['Average gross'])

# Limpeza da coluna 'Tour title'
df['Tour title'] = (
    df['Tour title']
    .str.replace(r'[†‡*]', '', regex=True)  # Remove símbolos especiais
    .str.replace(r'\[[^\]]+\]', '', regex=True)  # Remove colchetes com conteúdo
    .str.replace(r'&', '', regex=True)  # Substitui & por "and" (opcional)
    .str.replace(r'\.', '', regex=True)  # Remove pontos (opcional)
    .str.strip()  # Remove espaços extras
)


# Extrair anos
def extrair_anos(texto):
    if pd.isnull(texto):
        return None, None
    
    anos = re.findall(r'\d{4}', str(texto))
    
    if len(anos) == 1:
        ano = int(anos[0])
        return ano, ano
    
    elif len(anos) >= 2:
        ano_inicio = int(anos[0])
        ano_fim = int(anos[-1])
        
        # Garante que ano_inicio <= ano_fim
        if ano_inicio > ano_fim:
            ano_inicio, ano_fim = ano_fim, ano_inicio
        
        return ano_inicio, ano_fim

    return None, None


df[['Start Year', 'End Year']] = df['Year(s)'].apply(lambda x: pd.Series(extrair_anos(x)))

# Selecionar colunas finais
colunas_desejadas = [
    'Rank',
    'Actual gross',
    'Adjustedgross (in 2022 dollars)',
    'Artist',
    'Tour title',
    'Shows',
    'Average gross',
    'Start Year',
    'End Year'
]

df_limpo = df[colunas_desejadas]

# Exporta para um arquivo CSV
saida_csv = '/volume/csv_limpo.csv'

try:
    df_limpo.to_csv(saida_csv, index=False, encoding='utf-8')
    print(f"Arquivo limpo e formatado com sucesso!, salvo como 'csv_limpo.csv'")
except Exception as e:
    print(f"ERRO: Ocorreu um erro ao salvar o arquivo: {e}")