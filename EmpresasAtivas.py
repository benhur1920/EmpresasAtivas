import pandas as pd
import os



# Pegar o arquivo de empresas ativas no portal da Prefeitura
def entrada_de_dados():
    mensagem('Inciando leitura do dataset')
    #Ler a Url
    url = 'http://dados.recife.pe.gov.br/dataset/eb9b8a72-6e51-4da2-bc2b-9d83e1f198b9/resource/87fc9349-312c-4dcb-a311-1c97365bd9f5/download/empresasativender.csv'
    # Criar o dataFrame 
    try:
        dados = pd.read_csv(url, sep=';', encoding='utf-8', low_memory=False)
    except Exception as e:
        mensagem(f"Erro ao ler a URL: {e}")
        return None
    return dados

# Criar a coluna com nome do grupos - (Comércio, Servios, Agropecuaria, Construcao civil e Indústria)
def rotina_para_criar_coluna_nome_grupo(dados):
    mensagem('Inciando tratamento de dados')
    # Eliminar as duplicatas, filtrando a coluna cnpj que apenas um Cnpj
    # dados = dados.groupby('cnpj').first().reset_index()
    # Criar um dicionário para criar uma coluna de Grupo para classificar a coluna nome_grupo e diminuir para 05 grupos
    substituicoes = {"CONSERVAÇÃO E LIMPEZA": "Serviços",
                 "OUTRAS ATIVIDADES VAREJISTAS": "Comércio",
                 "ELETRODOMESTICO, VEICULO, PECAS E ACESSORIOS": "Comércio",
                 "SERVICOS PUBLICOS, COMUNITARIOS E SOCIAIS": "Serviços",
                 "SERVICOS DE INFORMATICA": "Comércio",
                 "GUARDA E LOCACAO DE BENS MOVEIS": "Serviços",
                 "FOTOGRAFICO, CINEMATOGRAFICO, REPROGRAFICO": "Serviços",
                 "SUPERMERCADOS E LOJAS DE DEPARTAMENTOS": "Comércio",
                 "TRANSPORTE E COMUNICACAO": "Serviços",
                 "ANALISE, PESQUISA DE MERCADO E PUBLICIDADE": "Serviços",
                 "EDUCACAO": "Serviços",
                 "REPRESENTACAO, AGENCIAMENTO, CORRETAGEM": "Serviços",
                 "SAUDE": "Serviços",
                 "INSTALACAO, COLOCACAO E MONTAGEM": "Serviços",
                 "COMERCIO ATACADISTA": "Comércio",
                 "INDUSTRIA GERAL": "Indústria",
                 "OUTROS SERVICOS": "Serviços",
                 "BELEZA E HIGIENE PESSOAL": "Serviços",
                 "CONSTRUCAO CIVIL": "Construção Civil",
                 "ATIVIDADES AGROPECUARIAS E EXTRATIVAS": "Agropecuária",
                 "INSTITUICOES FINANCEIRAS E SECURITARIAS": "Serviços",
                 "JURIDICO, ECONOMICO E TECNICO ADMINISTRATIVO": "Serviços",
                 "TECNICO-CIENTIFICO": "Serviços",
                 "FORNECIMENTO DE MAO-DE-OBRA": "Serviços",
                 "TURISMO, HOSPEDAGEM E ASSEMELHADOS": "Serviços",
                 "CONTABILIDADE, CONSULTORIA E ASSESSORIA": "Serviços",
                 "DIVERSOES PUBLICAS": "Serviços",
                 "SERVICOS FUNERARIOS": "Serviços",
                 "VETERINARIO E SIMILARES": "Serviços"}
    # Aplique as substituições na coluna 'nome_grupo' e armazene o resultado na nova coluna 'Grupo'
    dados['Grupo'] = dados['nome_grupo'].replace(substituicoes)
    return dados


# alterando o nome do bairro 'alto do mandu sitio grande para alto do mandu'
def corrigir_nome_de_bairros(dados):
    substituicoes_bairros = {
        'Alto do Mandu   Sitio Grande': 'Alto do Mandu',
        'Cohab   Ibura de Cima': 'Cohab',
        'Sitio dos Pintos   Sao Bras': 'Sitio dos Pintos'
    }
    dados['nome_bairro'] = dados['nome_bairro'].replace(substituicoes_bairros)
    return dados

# Converter a coluna para o formato datetime
def converter_coluna_data_abertura_empresa_para_formato_datatime(dados):
    dados['data_abertura_empresa'] = pd.to_datetime(
    dados['data_abertura_empresa'], errors='coerce')
    return dados

# Filtrar as linhas onde o ano é maior ou igual a 2020
def pegar_os_dados_com_data_maior_do_que_2020_incluso(dados):
    dados = dados[dados['data_abertura_empresa'].dt.year >= 2020]
    return dados


# Substituir o ponto por vírgula nas colunas de latitude e longitude
def ajustar_coordenadas(dados):
    dados['latitude'] = dados['latitude'].astype(str).str.replace('.', ',')
    dados['longitude'] = dados['longitude'].astype(str).str.replace('.', ',')
    return dados


# Usar o title na base de dados
def deixar_os_dados_como_primeira_string_maisculo(dados):
    colunas_para_transformar = [ 'razao_social','nome_fantasia', 'nome_logradouro', 'nome_bairro',
                          'situacao_empresa', 'nome_grupo', 'desc_atividade', 'Grupo']  # Liste as colunas
    dados[colunas_para_transformar] = dados[colunas_para_transformar].apply(lambda x: x.str.title())
    return dados


# Exportar os dados agrupados para um arquivo CSV
def gerar_arquivo_csv(dados):
    try:
        dados.to_csv(r'C:\Users\Ben-Hur\OneDrive\Desktop\Projeto Prefeitura\Arquivos Fontes\saida\Empresas.csv', index=False, sep=';', encoding='utf-8')
        mensagem('Arquivo gerado com sucesso')
        mensagem('Fim do programa. Até o próximo mês!!!')
    except Exception as ex:
        mensagem(f"Erro ao gerar o arquivo CSV: {ex}")

def mensagem(mensagem):
    print(f'\n{mensagem}')

def main():
    dados = entrada_de_dados()
    dados = rotina_para_criar_coluna_nome_grupo(dados)
    dados = corrigir_nome_de_bairros(dados)
    dados = converter_coluna_data_abertura_empresa_para_formato_datatime(dados)
    dados = pegar_os_dados_com_data_maior_do_que_2020_incluso(dados)
    dados = ajustar_coordenadas(dados)
    dados = deixar_os_dados_como_primeira_string_maisculo(dados)
    dados = gerar_arquivo_csv(dados)
   

# Definição do programa principal será o main()
if __name__ == '__main__':
    main()
