from extract import extract_data
from transform import transform_data
from load import load_data
from kpi import calculate_kpis

import logging



logging.basicConfig(
    filename='../logs/pipeline.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)




INPUT_PATH = '../data/raw/sales.csv'

OUTPUT_PATH = '../data/processed/sales_transformed.csv'




def pipeline():

    try:

        print('Iniciando pipeline...')
        logging.info('Pipeline iniciado')



        logging.info('Extraindo dados')

        df = extract_data(INPUT_PATH)

        print('Dados extraídos com sucesso.')



        logging.info('Transformando dados')

        df = transform_data(df)

        print('Dados transformados com sucesso.')



        logging.info('Calculando KPIs')

        calculate_kpis(df)



        logging.info('Salvando dados processados')

        load_data(df, OUTPUT_PATH)

        print('Dados salvos com sucesso.')

        logging.info('Pipeline finalizado com sucesso')

        print('Pipeline finalizado.')

    except Exception as e:

        logging.error(f'Erro no pipeline: {e}')

        print(f'Erro no pipeline: {e}')



if __name__ == "__main__":

    pipeline()