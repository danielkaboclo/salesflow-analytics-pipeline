import matplotlib.pyplot as plt

def sales_by_region(df):

    vendas = df.groupby('regiao')['total_vendas'].sum()

    vendas.plot(kind='bar')

    plt.title('Vendas por Região')

    plt.xlabel('Região')

    plt.ylabel('Faturamento')

    plt.show()