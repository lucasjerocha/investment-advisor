"""
Funções utilitárias reutilizáveis para análises
"""
import pandas as pd
import numpy as np
from scipy import stats


def carregar_dados(caminho):
    """
    Carrega dados de um arquivo CSV
    
    Parameters:
    -----------
    caminho : str
        Caminho do arquivo CSV
        
    Returns:
    --------
    pd.DataFrame
        DataFrame com os dados carregados
    """
    return pd.read_csv(caminho)


def resumo_descritivo(df):
    """
    Retorna resumo descritivo de um DataFrame
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame a ser analisado
        
    Returns:
    --------
    dict
        Dicionário com estatísticas descritivas
    """
    return {
        'shape': df.shape,
        'colunas': df.columns.tolist(),
        'tipos': df.dtypes.to_dict(),
        'valores_faltantes': df.isnull().sum().to_dict(),
        'resumo_numerico': df.describe().to_dict()
    }


def teste_normalidade(dados, metodo='shapiro'):
    """
    Testa normalidade dos dados
    
    Parameters:
    -----------
    dados : array-like
        Dados para teste
    metodo : str
        'shapiro' ou 'anderson'
        
    Returns:
    --------
    tuple (statistic, p-value)
    """
    if metodo == 'shapiro':
        return stats.shapiro(dados)
    elif metodo == 'anderson':
        return stats.anderson(dados)
    else:
        raise ValueError("Método deve ser 'shapiro' ou 'anderson'")


def teste_correlacao(x, y, metodo='pearson'):
    """
    Calcula correlação entre duas variáveis
    
    Parameters:
    -----------
    x, y : array-like
        Variáveis para correlação
    metodo : str
        'pearson', 'spearman' ou 'kendall'
        
    Returns:
    --------
    tuple (correlacao, p-value)
    """
    if metodo == 'pearson':
        return stats.pearsonr(x, y)
    elif metodo == 'spearman':
        return stats.spearmanr(x, y)
    elif metodo == 'kendall':
        return stats.kendalltau(x, y)
    else:
        raise ValueError("Método deve ser 'pearson', 'spearman' ou 'kendall'")


def salvar_resultados(dados, caminho_saida):
    """
    Salva resultados em arquivo CSV
    
    Parameters:
    -----------
    dados : pd.DataFrame
        Dados a salvar
    caminho_saida : str
        Caminho do arquivo de saída
    """
    dados.to_csv(caminho_saida, index=False)
    print(f"Resultados salvos em: {caminho_saida}")
