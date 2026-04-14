import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler


def exibir_informacoes_basicas(df: pd.DataFrame) -> None:
    print("\n=== 5 PRIMEIRAS LINHAS ===")
    print(df.head())

    print("\n=== DIMENSAO DO DATASET ===")
    print(f"Registros: {df.shape[0]}")
    print(f"Colunas: {df.shape[1]}")

    print("\n=== TIPOS DE DADOS ===")
    print(df.dtypes)


def tratar_dados_ausentes(df: pd.DataFrame) -> pd.DataFrame:
    print("\n=== VALORES NULOS (ANTES) ===")
    print(df.isna().sum())

    colunas_texto = df.select_dtypes(include=["object"]).columns
    df[colunas_texto] = df[colunas_texto].replace(["nan", "NaN", ""], np.nan)

    colunas_numericas = df.select_dtypes(include=["number"]).columns
    for coluna in colunas_numericas:
        df[coluna] = df[coluna].fillna(df[coluna].median())

    colunas_categoricas = df.select_dtypes(include=["object"]).columns
    for coluna in colunas_categoricas:
        if df[coluna].isna().any():
            moda = df[coluna].mode(dropna=True)
            valor_moda = moda.iloc[0] if not moda.empty else "Nao informado"
            df[coluna] = df[coluna].fillna(valor_moda)

    print("\n=== VALORES NULOS (DEPOIS) ===")
    print(df.isna().sum())
    return df


def tratar_duplicatas(df: pd.DataFrame) -> pd.DataFrame:
    total_duplicatas = df.duplicated().sum()
    print("\n=== DUPLICATAS ===")
    print(f"Duplicatas encontradas: {total_duplicatas}")

    if total_duplicatas > 0:
        df = df.drop_duplicates(keep="first").copy()
        print(f"Duplicatas removidas. Novo total de registros: {df.shape[0]}")
    else:
        print("Nao ha duplicatas exatas para remover.")

    return df


def tratar_datas(df: pd.DataFrame, coluna_data: str = "data_compra") -> pd.DataFrame:
    if coluna_data not in df.columns:
        print(f"\nColuna de data '{coluna_data}' nao encontrada.")
        return df

    serie_data = df[coluna_data].astype(str).str.strip()
    mask_iso = serie_data.str.match(r"^\d{4}[-/]\d{2}[-/]\d{2}$", na=False)
    mask_br = serie_data.str.match(r"^\d{2}/\d{2}/\d{4}$", na=False)

    datas_iso = pd.Series(pd.NaT, index=df.index, dtype="datetime64[ns]")
    datas_br = pd.Series(pd.NaT, index=df.index, dtype="datetime64[ns]")

    datas_iso.loc[mask_iso] = pd.to_datetime(
        serie_data.loc[mask_iso], errors="coerce", format="%Y-%m-%d"
    )
    faltantes_iso = datas_iso[mask_iso].isna()
    if faltantes_iso.any():
        idx_faltantes = datas_iso[mask_iso][faltantes_iso].index
        datas_iso.loc[idx_faltantes] = pd.to_datetime(
            serie_data.loc[idx_faltantes], errors="coerce", format="%Y/%m/%d"
        )

    datas_br.loc[mask_br] = pd.to_datetime(
        serie_data.loc[mask_br], errors="coerce", format="%d/%m/%Y"
    )
    df[coluna_data] = datas_iso.fillna(datas_br)

    if df[coluna_data].isna().any():
        datas_validas = df[coluna_data].dropna().sort_values()
        if not datas_validas.empty:
            data_mediana = datas_validas.iloc[len(datas_validas) // 2]
            df[coluna_data] = df[coluna_data].fillna(data_mediana)

    df["ano_compra"] = df[coluna_data].dt.year
    df["mes_compra"] = df[coluna_data].dt.month
    df["dia_semana_compra"] = df[coluna_data].dt.day_name()

    print("\n=== CONVERSAO DE DATAS ===")
    print(df[[coluna_data, "ano_compra", "mes_compra", "dia_semana_compra"]].head())
    return df


def analisar_e_tratar_outliers(df: pd.DataFrame) -> pd.DataFrame:
    print("\n=== OUTLIERS (IQR) ===")
    colunas_numericas = df.select_dtypes(include=["number"]).columns

    for coluna in colunas_numericas:
        q1 = df[coluna].quantile(0.25)
        q3 = df[coluna].quantile(0.75)
        iqr = q3 - q1

        if iqr == 0:
            print(f"{coluna}: variacao insuficiente para detectar outliers.")
            continue

        limite_inferior = q1 - 1.5 * iqr
        limite_superior = q3 + 1.5 * iqr
        mascara_outliers = (df[coluna] < limite_inferior) | (df[coluna] > limite_superior)
        print(f"{coluna}: {int(mascara_outliers.sum())} outlier(s)")
        df[coluna] = df[coluna].clip(lower=limite_inferior, upper=limite_superior)

    return df


def aplicar_normalizacao_e_encoding(df: pd.DataFrame) -> pd.DataFrame:
    colunas_numericas = df.select_dtypes(include=["number"]).columns.tolist()
    colunas_categoricas = df.select_dtypes(include=["object"]).columns.tolist()

    colunas_para_normalizar = [c for c in colunas_numericas if c not in ["id_cliente"]]
    if colunas_para_normalizar:
        scaler = MinMaxScaler()
        df[colunas_para_normalizar] = scaler.fit_transform(df[colunas_para_normalizar])

    df_codificado = pd.get_dummies(df, columns=colunas_categoricas, drop_first=True)
    print("\n=== NORMALIZACAO E ENCODING ===")
    print(f"Total de colunas apos encoding: {df_codificado.shape[1]}")
    return df_codificado