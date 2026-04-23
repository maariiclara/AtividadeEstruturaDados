# Json

import pandas as pd

dados_json = {
    "Nome": ["João", "Maria", "Clara", "Pedro", "Anna"],
    "Idade": [25, 30, 22, 35, 28],
    "Cidade": ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Salvador", "Fortaleza"]
}   

df_json = pd.DataFrame(dados_json)

df_json.to_json("dados_json .json", orient="records", lines=False) # salvar o arquivo json
# orient="records" para salvar cada linha como um registro separado
# lines=False não salva cada linha como um registro separado