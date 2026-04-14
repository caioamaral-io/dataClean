from pathlib import Path

import pandas as pd


def gerar_visualizacoes(df_original: pd.DataFrame, pasta_saida: Path) -> None:
    try:
        import matplotlib.pyplot as plt
        import seaborn as sns
    except ImportError:
        print("\nMatplotlib/Seaborn nao disponiveis. Pulando visualizacoes.")
        return

    pasta_saida.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(8, 5))
    sns.histplot(df_original["renda_anual"], kde=True)
    plt.title("Distribuicao da Renda Anual")
    plt.xlabel("Renda Anual")
    plt.tight_layout()
    plt.savefig(pasta_saida / "histograma_renda.png", dpi=120)
    plt.close()

    plt.figure(figsize=(9, 5))
    sns.boxplot(data=df_original, x="categoria_produto", y="valor_compra")
    plt.title("Valor de Compra por Categoria")
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.savefig(pasta_saida / "boxplot_categoria_valor.png", dpi=120)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df_original, x="idade", y="valor_compra", hue="genero")
    plt.title("Idade x Valor de Compra")
    plt.tight_layout()
    plt.savefig(pasta_saida / "scatter_idade_valor.png", dpi=120)
    plt.close()

    plt.figure(figsize=(8, 6))
    correlacao = df_original.select_dtypes(include=["number"]).corr()
    sns.heatmap(correlacao, annot=True, fmt=".2f", cmap="Blues")
    plt.title("Correlacao entre Variaveis Numericas")
    plt.tight_layout()
    plt.savefig(pasta_saida / "heatmap_correlacao.png", dpi=120)
    plt.close()

    print(f"\nVisualizacoes salvas em: {pasta_saida}")