import streamlit as st
import pandas as pd

df = pd.read_csv('../data/processed/sales_transformed.csv')


faturamento = df['total_vendas'].sum()

ticket_medio = df['total_vendas'].mean()

maior_venda = df['total_vendas'].max()


pagamentos = df['pagamento'].value_counts()

metodo_mais_usado = pagamentos.idxmax()

quantidade = pagamentos.max()


st.title('SalesFlow Analytics Dashboard')

st.subheader('Indicadores Gerais')

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    'Faturamento',
    f'R$ {faturamento:,.2f}'
)

col2.metric(
    'Ticket Médio',
    f'R$ {ticket_medio:,.2f}'
)

col3.metric(
    'Maior Venda',
    f'R$ {maior_venda:,.2f}'
)

col4.metric(
    'Pagamento Mais Usado',
    f'{metodo_mais_usado}',
    f'{quantidade} transações'
)

st.subheader('Dados Processados')

st.dataframe(df)