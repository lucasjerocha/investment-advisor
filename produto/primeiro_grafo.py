import operator
from typing import Annotated, TypedDict
from langgraph.graph import END, StateGraph

from utils.kb_noticias import carregar_noticias
from produto.nodes import (
    classify_asset_class,
    criptos_analysis,
    internacional_analysis,
    macro_analysis,
    padronizacao_noticia,
    renda_fixa_analysis,
    renda_variavel_analysis,
    route_assets,
)


class GraphState(TypedDict, total=False):
    news_text: str
    macro_analysis: str
    asset_classes: list[str]
    completed_asset_classes: Annotated[list[str], operator.add]
    renda_fixa_analysis: str
    renda_variavel_analysis: str
    criptos_analysis: str
    internacional_analysis: str
    specialized_analyses: dict


def build_graph():
    graph = StateGraph(GraphState)
    graph.add_node("macro_analysis", macro_analysis)
    graph.add_node("classify_asset_class", classify_asset_class)
    graph.add_node("renda_fixa_analysis", renda_fixa_analysis)
    graph.add_node("renda_variavel_analysis", renda_variavel_analysis)
    graph.add_node("criptos_analysis", criptos_analysis)
    graph.add_node("internacional_analysis", internacional_analysis)
    graph.add_node("padronizacao_noticia", padronizacao_noticia)
    graph.set_entry_point("macro_analysis")
    graph.add_edge("macro_analysis", "classify_asset_class")
    graph.add_conditional_edges(
        "classify_asset_class",
        route_assets,
        {
            "renda_fixa_analysis": "renda_fixa_analysis",
            "renda_variavel_analysis": "renda_variavel_analysis",
            "criptos_analysis": "criptos_analysis",
            "internacional_analysis": "internacional_analysis",
        },
    )
    graph.add_edge("renda_fixa_analysis", "padronizacao_noticia")
    graph.add_edge("renda_variavel_analysis", "padronizacao_noticia")
    graph.add_edge("criptos_analysis", "padronizacao_noticia")
    graph.add_edge("internacional_analysis", "padronizacao_noticia")
    graph.add_edge("padronizacao_noticia", END)
    return graph.compile()


if __name__ == "__main__":
    app = build_graph()
    noticias = carregar_noticias()
    noticia = noticias[0]
    result = app.invoke(
        {
            "news_text": f"{noticia['title']}\n\n{noticia['content']}",
        }
    )
    print("Macro analysis:")
    print(result["macro_analysis"])
    print("\nAsset classes:")
    print(result["asset_classes"])
    print("\nPadronizacao:")
    print(result.get("specialized_analyses"))
