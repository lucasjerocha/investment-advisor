import json
from typing import TypedDict

from langgraph.graph import END, StateGraph

from openai_chat_completions import chat_completion_structured
from produto.prompts_grafo2 import (
    SYSTEM_PROMPT_CRUZAMENTO,
    SYSTEM_PROMPT_DECISAO,
    USER_PROMPT_CRUZAMENTO,
    USER_PROMPT_DECISAO,
)
from utils.kb_clientes import (
    avaliar_portfolio_vs_recomendacao,
    consultar_saldo_parado,
    listar_investor_ids,
    montar_contexto_cliente,
    resumir_contexto_cliente,
)


CRUZAMENTO_SCHEMA = {
    "type": "object",
    "properties": {
        "investor_id": {"type": "string"},
        "cenario": {"type": "string"},
        "resumo_do_mercado": {"type": "string"},
        "resumo_do_cliente": {"type": "string"},
        "pressures_consideradas": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "classe": {"type": "string"},
                    "subtipo": {"type": "string"},
                    "ativo": {"anyOf": [{"type": "string"}, {"type": "null"}]},
                    "news_ids": {
                        "type": "array",
                        "items": {"type": "string"},
                    },
                    "direcao": {"type": "string"},
                    "forca": {"type": "number"},
                },
                "required": ["classe", "subtipo", "ativo", "news_ids", "direcao", "forca"],
                "additionalProperties": False,
            },
        },
        "recomendacao_candidata": {
            "type": "object",
            "properties": {
                "tipo": {
                    "type": "string",
                    "enum": ["reallocacao", "compra_unica", "manter", "usar_saldo_parado"],
                },
                "foco_principal": {"type": "string"},
                "ativo_principal": {"anyOf": [{"type": "string"}, {"type": "null"}]},
                "acao_principal": {"type": "string"},
                "descricao": {"type": "string"},
                "intensidade": {
                    "type": "string",
                    "enum": ["baixa", "moderada", "alta"],
                },
            },
            "required": [
                "tipo",
                "foco_principal",
                "ativo_principal",
                "acao_principal",
                "descricao",
                "intensidade",
            ],
            "additionalProperties": False,
        },
        "evidencias_noticias": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "news_ids": {"type": "array", "items": {"type": "string"}},
                    "classe": {"type": "string"},
                    "subtipo": {"type": "string"},
                    "ativo": {"anyOf": [{"type": "string"}, {"type": "null"}]},
                    "resumo": {"type": "string"},
                    "efeito_na_recomendacao": {"type": "string"},
                },
                "required": [
                    "news_ids",
                    "classe",
                    "subtipo",
                    "ativo",
                    "resumo",
                    "efeito_na_recomendacao",
                ],
                "additionalProperties": False,
            },
        },
        "justificativa": {"type": "array", "items": {"type": "string"}},
        "alertas": {"type": "array", "items": {"type": "string"}},
    },
    "required": [
        "investor_id",
        "cenario",
        "resumo_do_mercado",
        "resumo_do_cliente",
        "pressures_consideradas",
        "recomendacao_candidata",
        "evidencias_noticias",
        "justificativa",
        "alertas",
    ],
    "additionalProperties": False,
}


DECISAO_SCHEMA = {
    "type": "object",
    "properties": {
        "investor_id": {"type": "string"},
        "enviar_push": {"type": "boolean"},
        "motivo": {"type": "string"},
        "canal": {"type": "string", "enum": ["push", "nao_enviar"]},
        "mensagem_curta": {"type": "string"},
    },
    "required": ["investor_id", "enviar_push", "motivo", "canal", "mensagem_curta"],
    "additionalProperties": False,
}


class Graph2State(TypedDict, total=False):
    investor_id: str
    pressures: list[dict]
    cliente_contexto: dict
    entendimento_cliente: dict
    saldo_parado: dict
    pressures_prioritarias: list[dict]
    cruzamento_portfolio: dict
    decisao_envio: dict
    resultado_final: dict


def entendimento_cliente(state):
    investor_id = state["investor_id"]
    contexto = montar_contexto_cliente(investor_id)
    return {
        "cliente_contexto": contexto,
        "entendimento_cliente": resumir_contexto_cliente(contexto),
    }


def _extrair_ativos_em_carteira(portfolio):
    posicoes = (portfolio or {}).get("posicoes") or {}
    ativos = set()
    for bloco in posicoes.values():
        if isinstance(bloco, dict):
            for ativo in bloco.keys():
                if ativo not in {"pos", "pre", "ipca"}:
                    ativos.add(ativo)
    return ativos


def _selecionar_pressures_prioritarias(pressures, analise_portfolio, ativos_em_carteira, limite=4):
    classes_abaixo = set(analise_portfolio.get("classes_abaixo", []))
    classes_acima = set(analise_portfolio.get("classes_acima", []))
    classes_dentro = set(analise_portfolio.get("classes_dentro", []))

    def score(pressure):
        classe = pressure.get("classe")
        ativo = pressure.get("ativo")
        trace = pressure.get("trace") or {}
        base = float(pressure.get("forca") or 0.0)
        if classe in classes_abaixo:
            base += 3.0
        elif classe in classes_acima:
            base += 2.0
        elif classe in classes_dentro:
            base += 1.0
        if ativo and ativo in ativos_em_carteira:
            base += 4.0
            if pressure.get("direcao") == "negativa":
                base += 1.0
        elif ativo:
            base += 1.0
        if trace.get("tipo") == "micro":
            base += 0.25
        return base

    selecionadas = sorted(pressures, key=score, reverse=True)[:limite]
    compactas = []
    for pressure in selecionadas:
        trace = pressure.get("trace") or {}
        compactas.append(
            {
                "classe": pressure.get("classe"),
                "subtipo": pressure.get("subtipo"),
                "ativo": pressure.get("ativo"),
                "news_ids": trace.get("noticias", []),
                "direcao": pressure.get("direcao"),
                "forca": pressure.get("forca"),
                "resumo": trace.get("resumo", ""),
                "tipo": trace.get("tipo", ""),
            }
        )
    return compactas


def cruzamento_portfolio(state):
    cliente_json = json.dumps(state["entendimento_cliente"], ensure_ascii=False, indent=2)
    analise_portfolio = avaliar_portfolio_vs_recomendacao(state["cliente_contexto"])
    portfolio_json = json.dumps(analise_portfolio, ensure_ascii=False, indent=2)
    saldo_parado = consultar_saldo_parado(state["investor_id"])
    saldo_parado_json = json.dumps(saldo_parado, ensure_ascii=False, indent=2)
    ativos_em_carteira = _extrair_ativos_em_carteira(state["cliente_contexto"].get("portfolio_atual"))
    pressures_prioritarias = _selecionar_pressures_prioritarias(
        state.get("pressures", []),
        analise_portfolio,
        ativos_em_carteira,
    )
    pressures_prioritarias_json = json.dumps(
        pressures_prioritarias,
        ensure_ascii=False,
        indent=2,
    )
    resposta = chat_completion_structured(
        SYSTEM_PROMPT_CRUZAMENTO,
        USER_PROMPT_CRUZAMENTO,
        "grafo2_cruzamento",
        CRUZAMENTO_SCHEMA,
        cliente_json=cliente_json,
        portfolio_json=portfolio_json,
        saldo_parado_json=saldo_parado_json,
        pressures_prioritarias_json=pressures_prioritarias_json,
    )
    return {
        "saldo_parado": saldo_parado,
        "pressures_prioritarias": pressures_prioritarias,
        "cruzamento_portfolio": json.loads(resposta),
    }


def decisao_envio(state):
    cliente_json = json.dumps(state["entendimento_cliente"], ensure_ascii=False, indent=2)
    recomendacao_json = json.dumps(state["cruzamento_portfolio"], ensure_ascii=False, indent=2)
    resposta = chat_completion_structured(
        SYSTEM_PROMPT_DECISAO,
        USER_PROMPT_DECISAO,
        "grafo2_decisao",
        DECISAO_SCHEMA,
        cliente_json=cliente_json,
        recomendacao_json=recomendacao_json,
    )
    return {
        "decisao_envio": json.loads(resposta),
        "resultado_final": {
            "recomendacao_candidata": state["cruzamento_portfolio"],
            "decisao_envio": json.loads(resposta),
        },
    }


def build_graph2():
    graph = StateGraph(Graph2State)
    graph.add_node("entendimento_cliente", entendimento_cliente)
    graph.add_node("cruzamento_portfolio", cruzamento_portfolio)
    graph.add_node("decisao_envio", decisao_envio)
    graph.set_entry_point("entendimento_cliente")
    graph.add_edge("entendimento_cliente", "cruzamento_portfolio")
    graph.add_edge("cruzamento_portfolio", "decisao_envio")
    graph.add_edge("decisao_envio", END)
    return graph.compile()


def executar_debug_grafo2(investor_id="inv_001", pressures=None):
    if pressures is None:
        pressures = []

    estado = {"investor_id": investor_id, "pressures": pressures}
    saida_entendimento = entendimento_cliente(estado)
    estado.update(saida_entendimento)

    saida_cruzamento = cruzamento_portfolio(estado)
    estado.update(saida_cruzamento)

    saida_decisao = decisao_envio(estado)
    estado.update(saida_decisao)

    return {
        "entendimento_cliente": saida_entendimento,
        "saldo_parado": saida_cruzamento.get("saldo_parado", {}),
        "pressures_prioritarias": saida_cruzamento.get("pressures_prioritarias", []),
        "cruzamento_portfolio": saida_cruzamento,
        "decisao_envio": saida_decisao,
        "resultado_final": saida_decisao.get("resultado_final", {}),
    }


def executar_segundo_grafo(investor_id: str) -> dict:
    """
    Função wrapper para usar no frontend Streamlit.
    
    Executa o segundo grafo (cruzamento + decisão) para um cliente específico.
    
    Args:
        investor_id: ID do cliente (ex: 'inv_001')
    
    Returns:
        dict: Recomendação estruturada com recomendacao_candidata e evidencias_noticias
    """
    from produto.processar_lote import executar_lote
    
    # Executar lote para obter pressures consolidadas
    try:
        lote = executar_lote()
        pressures = lote.get("pressures", [])
    except Exception as e:
        # Fallback: usar pressures vazio se lote falhar
        print(f"Aviso: Não foi possível carregar pressures do lote: {e}")
        pressures = []
    
    # Executar grafo para este cliente
    resultado = executar_debug_grafo2(investor_id, pressures)
    
    # Extrair a recomendação candidata já processada
    cruzamento = resultado.get("cruzamento_portfolio", {})
    recomendacao = cruzamento.get("cruzamento_portfolio", {})
    
    return recomendacao


def executar_demo_todos_clientes(pressures=None):
    if pressures is None:
        pressures = []

    resultados = {}
    for investor_id in listar_investor_ids():
        resultados[investor_id] = executar_debug_grafo2(investor_id, pressures)
    return resultados


if __name__ == "__main__":
    from produto.processar_lote import executar_lote

    lote = executar_lote()
    resultados = executar_demo_todos_clientes(lote.get("pressures", []))
    for investor_id, resultado in resultados.items():
        print(f"\n=== {investor_id} ===")
        print("Entendimento do cliente:")
        print(json.dumps(resultado["entendimento_cliente"], ensure_ascii=False, indent=2))
        print("\nSaldo parado consultado:")
        print(json.dumps(resultado["saldo_parado"], ensure_ascii=False, indent=2))
        print("\nPressures prioritarias:")
        print(json.dumps(resultado["pressures_prioritarias"], ensure_ascii=False, indent=2))
        print("\nCruzamento do portfolio:")
        print(json.dumps(resultado["cruzamento_portfolio"], ensure_ascii=False, indent=2))
        print("\nDecisao de envio:")
        print(json.dumps(resultado["decisao_envio"], ensure_ascii=False, indent=2))
        print("\nResultado final:")
        print(json.dumps(resultado["resultado_final"], ensure_ascii=False, indent=2))
