import pandas as pd

# Criando uma tabela
df = pd.DataFrame({
    'data': ["12/04/2026", "18/05/2026", "06/05/2026", "25/05/2026", "11/01/2026", "11/02/2026", "17/01/2026", "24/06/2026", "15/04/2026", "17/03/2026", "07/03/2026", "17/02/2026"],
    'produto': ["Chip", "Camera", "Gravador", "Fio 1,5mm", "Cabo Manga", "Parafusadeira", "Etiquetadora", "Cartucho", "Conector", "Lâmina", "LED", "Capacitor"],
    'quantidade': [50 , 60, 20, 10, 15, 5, 5, 30, 50, 10, 20, 30],
    'valor_unitario': [111.50, 70.00, 200.00, 100.00, 150.00, 600.00, 250.00, 50.00, 20.00, 10.5, 10.6, 5.99],
})

# Nomeando o nome do arquivo
file_name = 'vendas.xlsx'

# Criando uma nova coluna com o nome de receita
df['receita'] = df['quantidade'] * df['valor_unitario']

# Transformando a coluna data para o formato datetime e criando uma coluna para armazenar apenas o mês
df['data'] = pd.to_datetime(df['data'], format="%d/%m/%Y")
df['mes'] = df['data'].dt.month
df.to_excel("data/vendas.xlsx")
print("O documento foi salvo com sucesso!")