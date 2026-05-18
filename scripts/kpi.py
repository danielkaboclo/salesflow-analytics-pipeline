def calculate_kpis(df):

    faturamento = df['total_vendas'].sum()

    ticket_medio = df['total_vendas'].mean()

    maior_venda = df['total_vendas'].max()

    pagamentos = df['pagamento'].value_counts()

    metodo_mais_usado = pagamentos.idxmax()

    quantidade = pagamentos.max()

    print(f'Faturamento Total: {faturamento:.2f}')

    print(f'Ticket Médio: {ticket_medio:.2f}')

    print(f'Maior Venda: {maior_venda:.2f}')
    
    print(
    f'Método mais utilizado: {metodo_mais_usado} '
    f'com {quantidade} transações.'
)