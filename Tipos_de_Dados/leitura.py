import pandas as pd

df_excel = pd.read_excel("Tipos_de_Dados/dados_planilha.xlsx", sheet_name="Planilha Estruturada") # ler o arquivo excel - está criando uma variável
print(df_excel)