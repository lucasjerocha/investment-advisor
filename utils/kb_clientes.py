import json
from pathlib import Path


def carregar_json(caminho):
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


def carregar_perfis(caminho="kbs/perfil_investidor.json"):
    return carregar_json(caminho)


def listar_investor_ids(caminho="kbs/perfil_investidor.json"):
    return [item.get("id") for item in carregar_perfis(caminho).get("investors", []) if item.get("id")]


def carregar_portfolios(caminho="kbs/portfolio_atual.json"):
    return carregar_json(caminho)


def carregar_life_moments(caminho="kbs/life_moments.json"):
    return carregar_json(caminho)


def carregar_memoria_cliente(caminho="kbs/memoria_cliente.json"):
    return carregar_json(caminho)


def montar_contexto_cliente(investor_id):
    perfis = carregar_perfis().get("investors", [])
    portfolios = carregar_portfolios().get("portfolios", [])
    life_moments = carregar_life_moments().get("clients", [])
    memoria = carregar_memoria_cliente().get("clients", [])

    perfil = next((item for item in perfis if item.get("id") == investor_id), None)
    portfolio = next((item for item in portfolios if item.get("investor_id") == investor_id), None)
    life = next((item for item in life_moments if item.get("investor_id") == investor_id), None)
    memo = next((item for item in memoria if item.get("investor_id") == investor_id), None)

    return {
        "investor_id": investor_id,
        "perfil_investidor": perfil,
        "portfolio_atual": portfolio,
        "life_moments": life,
        "memoria_cliente": memo,
    }


def resumir_contexto_cliente(contexto):
    perfil = contexto.get("perfil_investidor") or {}
    portfolio = contexto.get("portfolio_atual") or {}
    life = contexto.get("life_moments") or {}
    memoria = contexto.get("memoria_cliente") or {}
    alocacao = perfil.get("alocacao_recomendada") or {}

    return {
        "investor_id": contexto.get("investor_id"),
        "perfil": perfil.get("perfil"),
        "objetivo": perfil.get("objetivo"),
        "horizonte_anos": perfil.get("horizonte_anos"),
        "tolerancia_risco": perfil.get("tolerancia_risco"),
        "liquidez_preferida": perfil.get("liquidez_preferida"),
        "alocacao_atual": portfolio.get("alocacao_atual"),
        "alocacao_recomendada": alocacao,
        "momento_de_vida": life.get("momento_de_vida"),
        "leitura_geral": life.get("leitura_geral"),
        "preferencias_duradouras": memoria.get("preferencias_duradouras"),
        "restricoes_persistentes": memoria.get("restricoes_persistentes"),
    }


def avaliar_portfolio_vs_recomendacao(contexto):
    perfil = contexto.get("perfil_investidor") or {}
    portfolio = contexto.get("portfolio_atual") or {}
    alocacao_atual = portfolio.get("alocacao_atual") or {}
    alocacao_recomendada = perfil.get("alocacao_recomendada") or {}

    comparacao = []
    classes_abaixo = []
    classes_acima = []
    classes_dentro = []

    for classe, faixa in alocacao_recomendada.items():
        if not isinstance(faixa, list) or len(faixa) != 2:
            continue
        minimo, maximo = faixa
        atual = alocacao_atual.get(classe, 0.0)
        if atual < minimo:
            status = "abaixo"
            classes_abaixo.append(classe)
        elif atual > maximo:
            status = "acima"
            classes_acima.append(classe)
        else:
            status = "dentro"
            classes_dentro.append(classe)

        comparacao.append(
            {
                "classe": classe,
                "alocacao_atual": atual,
                "faixa_recomendada": [minimo, maximo],
                "status": status,
                "desvio_min": round(atual - minimo, 4),
                "desvio_max": round(atual - maximo, 4),
            }
        )

    return {
        "perfil": perfil.get("perfil"),
        "objetivo": perfil.get("objetivo"),
        "alocacao_atual": alocacao_atual,
        "alocacao_recomendada": alocacao_recomendada,
        "comparacao_por_classe": comparacao,
        "classes_abaixo": classes_abaixo,
        "classes_acima": classes_acima,
        "classes_dentro": classes_dentro,
        "posicoes": portfolio.get("posicoes") or {},
    }


def consultar_saldo_parado(investor_id):
    saldos_mock = {
        "inv_001": {"saldo_parado": 1250.75, "moeda": "BRL"},
        "inv_002": {"saldo_parado": 4620.10, "moeda": "BRL"},
        "inv_003": {"saldo_parado": 10000.0, "moeda": "BRL"},
        "inv_004": {"saldo_parado": 0, "moeda": "BRL"},
        "inv_005": {"saldo_parado": 8200.40, "moeda": "BRL"},
        "inv_006": {"saldo_parado": 5400.00, "moeda": "BRL"},
        "inv_007": {"saldo_parado": 6350.00, "moeda": "BRL"},
        "inv_008": {"saldo_parado": 0, "moeda": "BRL"},
    }
    resultado = saldos_mock.get(investor_id, {"saldo_parado": 0.0, "moeda": "BRL"})
    return {
        "investor_id": investor_id,
        "saldo_parado": resultado["saldo_parado"],
        "moeda": resultado["moeda"],
        "fonte": "mock_api_saldo_parado",
    }
