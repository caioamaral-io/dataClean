from pathlib import Path

import pandas as pd

from config import DEFAULT_INPUT_CANDIDATES, DEFAULT_OUTPUT_FILE, FIGURES_DIR
from processing import (
    analisar_e_tratar_outliers,
    aplicar_normalizacao_e_encoding,
    exibir_informacoes_basicas,
    tratar_dados_ausentes,
    tratar_datas,
    tratar_duplicatas,
)
from visualization import gerar_visualizacoes


def _resolver_arquivo_entrada() -> Path:
    for caminho in DEFAULT_INPUT_CANDIDATES:
        if caminho.exists():
            return caminho
    raise FileNotFoundError(
        "Arquivo 'data/raw/dados_clientes.csv' nao encontrado."
    )


def executar_pipeline() -> pd.DataFrame:
    entrada = _resolver_arquivo_entrada()
    saida = DEFAULT_OUTPUT_FILE

    print("Iniciando tratamento de dados da DataClean Co...")
    print(f"Arquivo de entrada: {entrada}")
    df = pd.read_csv(entrada)
    exibir_informacoes_basicas(df)

    df = tratar_dados_ausentes(df)
    df = tratar_duplicatas(df)
    df = tratar_datas(df, coluna_data="data_compra")
    df = analisar_e_tratar_outliers(df)

    df_para_eda = df.copy()
    df_final = aplicar_normalizacao_e_encoding(df)

    saida.parent.mkdir(parents=True, exist_ok=True)
    df_final.to_csv(saida, index=False)
    print(f"\nDataset tratado exportado para: {saida}")

    gerar_visualizacoes(df_para_eda, FIGURES_DIR)
    print("\nTratamento concluido com sucesso.")
    return df_final