# dataClean
O dataClean é um pipeline de tratamento de dados em Python para preparação de datasets de clientes vendas para análise exploratória (EDA) e modelagem.

## Visão Geral

O projeto implementa um fluxo reproduzível de limpeza e transformação de dados, abordando:
- [x] Valores ausentes;
- [x] Formatos de data inconsistentes; 
- [x] Duplicatas;
- [x] Outliers em variáveis numéricas;

## Stack

| Biblioteca | Versão | Uso |
|------------|--------|-----|
| Python | 3.x | Linguagem base |
| pandas | 3.0.2 | Manipulação de dados |
| numpy | 2.4.4 | Operações numéricas |
| scikit-learn | 1.8.0 | Normalização (MinMaxScaler) |
| matplotlib | 3.10.8 | Visualizações |
| seaborn | 0.13.2 | Gráficos estatísticos |

## Estrutura do Projeto

```
.
|-- data/
|   |-- raw/
|   |   |-- dados_clientes.csv          # Dataset original
|-- outputs/
|   |-- processed/
|   |   |-- dados_clientes_tratado.csv  # Dados processados
|   |-- figures/                        # Gráficos gerados
|-- src/
|   |-- config.py                       # Configurações de caminhos
|   |-- processing.py                   # Lógica de limpeza
|   |-- visualization.py                # Geração de gráficos
|   |-- pipeline.py                     # Orquestração principal
|-- tratamento_dados.py                 # Script de execução
|-- requirements.txt                    # Dependências
|-- README.md
```

## Pipeline de Processamento

### 1. Análise Inicial
- [x] Inspeção das primeiras linhas
- [x] Verificação de dimensões e tipos de dados

### 2. Tratamento de Dados Ausentes
- [x] **Numéricas**: Preenchimento com mediana
- [x] **Categóricas**: Preenchimento com moda
- [x] Normalização de strings vazias e NaN

### 3. Remoção de Duplicatas
- [x] Detecção de linhas idênticas
- [x] Manutenção da primeira ocorrência

### 4. Padronização de Datas
- [x] Conversão da coluna `data_compra`
- [x] Suporte a múltiplos formatos (ISO, DD/MM/AAAA)
- [x] Criação de colunas derivadas: ano, mês, dia da semana

### 5. Tratamento de Outliers
- [x] Detecção por método IQR
- [x] Winsorização (limites ao intervalo IQR)
- [x] Preservação de registros

### 6. Transformação Final
- [x] **Normalização**: MinMaxScaler em variáveis numéricas (exceto IDs)
- [x] **Encoding**: One-hot encoding em variáveis categóricas

### 7. Geração de Saídas
- [x] CSV processado
- [x] Visualizações para EDA (histograma, boxplot, scatter, heatmap)

## Instalação e Execução

### Instalação
```bash
pip install -r requirements.txt
```

### Execução
```bash
python tratamento_dados.py
```

## Saídas Geradas

| Tipo | Localização | Descrição |
|------|-------------|-----------|
| Dataset tratado | `outputs/processed/dados_clientes_tratado.csv` | Dados limpos e transformados |
| Gráficos | `outputs/figures/*.png` | Visualizações para análise exploratória |

## Schema de Dados

| Coluna | Tipo | Descrição |
|--------|------|-----------|
| id_cliente | Numérico | Identificador único do cliente |
| nome | Texto | Nome do cliente |
| idade | Numérico | Idade em anos |
| genero | Categórico | Gênero |
| renda_anual | Numérico | Renda anual |
| categoria_produto | Categórico | Categoria do produto |
| valor_compra | Numérico | Valor da compra |
| data_compra | Data | Data da transação |
| regiao | Categórico | Região geográfica |

## Funcionalidades

### Módulos Principais

- [x] **config.py**: Definição de caminhos e configurações
- [x] **processing.py**: Funções de limpeza e transformação
- [x] **visualization.py**: Geração automática de gráficos
- [x] **pipeline.py**: Orquestração do fluxo completo

### Tratamentos Aplicados

- [x] **Limpeza de dados**: Remoção de inconsistências e padrões
- [x] **Transformação**: Normalização e encoding para modelagem
- [x] **Enriquecimento**: Criação de features derivadas (tempo)
- [x] **Validação**: Verificação de qualidade em cada etapa

## Observações

- [x] O pipeline é executado de forma idempotente
- [x] Logs informativos são exibidos durante o processamento
- [x] Erros são tratados com mensagens claras
- [x] Dependências opcionais (matplotlib/seaborn) não bloqueiam a execução