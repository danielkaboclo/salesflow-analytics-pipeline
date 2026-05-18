# SalesFlow Analytics Pipeline 🚀

Pipeline automatizado de dados de vendas desenvolvido com Python, Pandas e Streamlit para extração, transformação (ETL), geração de KPIs e visualização de indicadores de negócio.

---

## 📝 Visão Geral do Projeto

Este projeto simula um fluxo real de engenharia e análise de dados utilizado em ambientes corporativos. O objetivo é transformar dados brutos de vendas em insights estratégicos para a tomada de decisão.

O pipeline é responsável por:
- **Extrair** dados brutos de vendas de arquivos locais.
- **Transformar** e limpar os datasets (tratamento de nulos, conversão de tipos, remoção de duplicadas).
- **Calcular** KPIs de negócio cruciais para a empresa.
- **Carregar/Exportar** os dados tratados para a camada analítica.
- **Visualizar** os indicadores em um dashboard interativo.

---

## 📊 Regras de Negócio & KPIs Calculados

O pipeline processa a base de dados para extrair as seguintes métricas:
- **Faturamento Total:** Soma total das vendas no período.
- **Volume de Vendas:** Quantidade total de transações e produtos vendidos.
- **Ticket Médio:** Valor médio gasto por pedido.
- **Produtos Mais Vendidos:** Identificação do ranking de performance de produtos.
- **Análise Temporal:** Evolução do faturamento diário/mensal para identificação de tendências.

---

## 🛠️ Tecnologias Utilizadas

- **Python** (Linguagem principal)
- **Pandas** (Manipulação e tratamento dos dados)
- **Streamlit** (Construção do dashboard interativo)
- **Matplotlib/Seaborn** (Geração de gráficos estáticos)
- **Logging** (Monitoramento e rastreabilidade do pipeline)

---

## 📁 Estrutura do Projeto

```bash
salesflow-analytics-pipeline/
│
├── data/
│   ├── raw/               # Dados brutos recebidos (sales.csv)
│   └── processed/         # Dados limpos e agregados (sales_transformed.csv)
│
├── scripts/
│   ├── extract.py         # Módulo de extração de dados
│   ├── transform.py       # Módulo de limpeza e tratamento
│   ├── kpi.py             # Módulo de cálculo das regras de negócio
│   ├── load.py            # Módulo de carga dos dados tratados
│   ├── charts.py          # Funções auxiliares de plotagem
│   ├── app.py             # Interface e visualização do Streamlit
│   └── main.py            # Orquestrador do pipeline (ponto de entrada)
│
├── logs/
│   └── pipeline.log       # Arquivo de monitoramento das execuções
│
├── requirements.txt       # Dependências do projeto
└── README.md              # Documentação
