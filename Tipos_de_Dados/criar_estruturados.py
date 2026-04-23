# Dados Estruturados

# pip install pandas --> bibliotecas = conjunto de funções já prontas
# pip install openpyxl

import pandas as pd

# estrutura do dicionário
dados_planilha = {
    "Nome": ["João", "Maria", "Clara", "Pedro", "Anna"],
    "Idade": [25, 30, 22, 35, 28],
    "Cidade": ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Salvador", "Fortaleza"]
}   

df_planilha = pd.DataFrame(dados_planilha)
print(df_planilha)

with pd.ExcelWriter("dados_planilha.xlsx") as writer: # criar um arquivo excel
    df_planilha.to_excel(writer, sheet_name="Planilha Estruturada", index=False) # salvar o arquivo excel
    # index=False para não incluir o índice do DataFrame no arquivo Excel