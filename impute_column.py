#!/usr/bin/env python3
"""
Script simples e didático para imputação de valores faltantes (NaN) em uma coluna
de um arquivo CSV. Detecta automaticamente se a coluna é numérica ou categórica.

Saída: salva o CSV tratado em `saida_tratada.csv` no diretório atual.

Uso (ex):
    python impute_column.py caminho/para/arquivo.csv 3

Onde `3` é o índice da coluna (0-based) a ser imputada.
"""

import sys
from typing import Tuple

import pandas as pd
from pandas.api import types as pd_types


def ler_csv(caminho: str) -> pd.DataFrame:
    """Lê um CSV e retorna um DataFrame do pandas.

    Args:
        caminho: caminho para o arquivo CSV.

    Retorna:
        DataFrame lido.
    """
    # usa read_csv do pandas que funciona para a maioria dos CSVs
    return pd.read_csv(caminho)


def detectar_tipo_coluna(df: pd.DataFrame, indice: int) -> str:
    """Detecta automaticamente se a coluna indicada é numérica ou categórica.

    Args:
        df: DataFrame contendo os dados.
        indice: índice da coluna (0-based).

    Retorna:
        'numerica' ou 'categorica'.
    """
    # recuperar o nome da coluna a partir do índice
    nome_col = df.columns[indice]
    serie = df[nome_col]

    # pd_types.is_numeric_dtype verifica se dtype é numérico
    if pd_types.is_numeric_dtype(serie.dropna()):
        return "numerica"
    else:
        return "categorica"


def imputar_numerica_por_media(df: pd.DataFrame, indice: int) -> Tuple[pd.DataFrame, float]:
    """Imputa valores NaN em coluna numérica pela média (ignora NaN no cálculo).

    Args:
        df: DataFrame original.
        indice: índice da coluna a ser imputada.

    Retorna:
        Tupla (DataFrame tratado, valor_media_usado)
    """
    nome_col = df.columns[indice]
    serie = df[nome_col]

    # calcula a média ignorando NaN
    media = serie.mean()

    # substitui NaN pela média calculada
    df_tratado = df.copy()
    df_tratado[nome_col] = serie.fillna(media)

    return df_tratado, media


def imputar_categorica_por_moda(df: pd.DataFrame, indice: int) -> Tuple[pd.DataFrame, object]:
    """Imputa valores NaN em coluna categórica pela moda (valor mais frequente).

    Args:
        df: DataFrame original.
        indice: índice da coluna a ser imputada.

    Retorna:
        Tupla (DataFrame tratado, valor_moda_usado)
    """
    nome_col = df.columns[indice]
    serie = df[nome_col]

    # pandas.Series.mode() pode retornar múltiplos valores; escolhemos o primeiro
    modos = serie.mode(dropna=True)
    if modos.empty:
        # se não há moda (por exemplo, todos valores são NaN), escolhemos None
        moda = None
    else:
        moda = modos.iloc[0]

    df_tratado = df.copy()
    df_tratado[nome_col] = serie.fillna(moda)

    return df_tratado, moda


def salvar_csv(df: pd.DataFrame, caminho_saida: str = "saida_tratada.csv") -> None:
    """Salva o DataFrame em CSV no caminho especificado.

    Args:
        df: DataFrame a salvar.
        caminho_saida: caminho do arquivo de saída.
    """
    df.to_csv(caminho_saida, index=False)


def imprimir_resumo(acao: str, nome_col: str, valor_usado) -> None:
    """Imprime um resumo simples sobre a imputação realizada.

    Args:
        acao: 'média' ou 'moda'.
        nome_col: nome da coluna tratada.
        valor_usado: valor usado para imputação.
    """
    print(f"Coluna tratada: {nome_col}")
    print(f"Tipo de imputação: {acao}")
    print(f"Valor usado para imputação: {valor_usado}")
    print("Arquivo salvo como: saida_tratada.csv")


def validar_indice(df: pd.DataFrame, indice: int) -> None:
    """Valida se o índice fornecido está dentro do intervalo de colunas.

    Lança ValueError se inválido.
    """
    n = len(df.columns)
    if indice < 0 or indice >= n:
        raise ValueError(f"Índice inválido: {indice}. O arquivo tem {n} colunas (0..{n-1}).")


def main(argv):
    """Função principal que faz parsing simples dos argumentos e executa as etapas.

    Uso esperado: python impute_column.py caminho/para/arquivo.csv indice_coluna
    """
    if len(argv) != 3:
        print("Uso: python impute_column.py caminho/para/arquivo.csv indice_coluna")
        print("Exemplo: python impute_column.py data/example.csv 2")
        sys.exit(1)

    caminho = argv[1]
    try:
        indice = int(argv[2])
    except ValueError:
        print("O índice da coluna deve ser um número inteiro (0-based).")
        sys.exit(1)

    try:
        df = ler_csv(caminho)
    except Exception as e:
        print(f"Erro ao ler o arquivo: {e}")
        sys.exit(1)

    try:
        validar_indice(df, indice)
    except ValueError as e:
        print(e)
        sys.exit(1)

    nome_col = df.columns[indice]
    tipo = detectar_tipo_coluna(df, indice)

    if tipo == "numerica":
        df_tratado, valor = imputar_numerica_por_media(df, indice)
        imprimir_resumo("média", nome_col, valor)
    else:
        df_tratado, valor = imputar_categorica_por_moda(df, indice)
        imprimir_resumo("moda", nome_col, valor)

    try:
        salvar_csv(df_tratado)
    except Exception as e:
        print(f"Erro ao salvar o arquivo: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv)
