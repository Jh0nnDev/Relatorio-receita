import pandas as pd
import matplotlib.pyplot as plt


# COMANDO PARA LER O ARQUIVO EM XLSX
df = pd.read_excel("data/vendas.xlsx")

# FUNÇÃO QUE FAZ O GRAFICO 
def receita_prod(df):
    receita_por_prdt = df.groupby('produto')['receita'].sum()
    plt.bar(receita_por_prdt.index, receita_por_prdt.values, color="green")
    plt.xticks(rotation=45)
    plt.title("Receita Total por Produto")
    plt.xlabel("Produtos")
    plt.ylabel("Receita")
    plt.tight_layout()
    plt.savefig("output/Receita_por_produto.png")
    plt.show()

# FUNÇÃO QUE FAZ O GRAFICO 
def receita_mes(df):
    receita_por_mes = df.groupby('mes')['receita'].sum()
    plt.title("Receita Total por Mês (2026)")
    plt.xlabel("Mês")
    plt.ylabel("Receita")
    plt.bar(receita_por_mes.index, receita_por_mes.values, color="green")
    plt.tight_layout()
    plt.savefig("output/my_plot.png")
    plt.show()


receita_mes(df)
receita_prod(df)