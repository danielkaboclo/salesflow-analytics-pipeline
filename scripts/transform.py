def transform_data(df):
    df = df.dropna()

    df['total_vendas'] = df['valor'] * df['quantidade']

    df['regiao'] = df['regiao'].str.upper()
    return df