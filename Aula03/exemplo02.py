# ======== Atividade Sala ========
import pandas as pd
import os

os.system('cls')
df_planilha_moveis = pd.read_csv('./Aula03/planilha_moveis.csv')
# print(df_planilha_moveis)

df_planilha_moveis['Custo Total de Vendas (R$)'] = (
    df_planilha_moveis['Preco'] *
    df_planilha_moveis['Vendidos']
)
# print(df_planilha_moveis)

total_custos = df_planilha_moveis['Custo Total de Vendas (R$)'].sum()
media_custos = df_planilha_moveis['Custo Total de Vendas (R$)'].mean()
menor_custo = df_planilha_moveis['Custo Total de Vendas (R$)'].min()
maior_custo = df_planilha_moveis['Custo Total de Vendas (R$)'].max()

print(f'Total das vendas: {total_custos}\nMédia das vendas: {media_custos}\nMenor venda: {menor_custo}\nMaior venda: {maior_custo}')