from produto.nodes import padronizacao_lote
from produto.primeiro_grafo import build_graph
from utils.kb_noticias import carregar_noticias


def executar_lote():
    app = build_graph()
    noticias = carregar_noticias()
    itens = []

    for idx, noticia in enumerate(noticias, start=1):
        resultado = app.invoke(
            {
                "news_text": f"{noticia['title']}\n\n{noticia['content']}",
            }
        )
        pressures = []
        for chave in (
            "renda_fixa_analysis",
            "renda_variavel_analysis",
            "criptos_analysis",
            "internacional_analysis",
        ):
            valor = resultado.get(chave)
            if isinstance(valor, dict) and valor.get("classe"):
                pressure = dict(valor)
                trace = dict(pressure.get("trace", {}))
                noticias_trace = list(trace.get("noticias", []))
                noticias_trace.append(f"news_{idx}")
                trace["noticias"] = noticias_trace
                pressure["trace"] = trace
                pressures.append(pressure)

        itens.append(
            {
                "news_id": f"news_{idx}",
                "pressures": pressures,
            }
        )

    return padronizacao_lote(itens)


if __name__ == "__main__":
    final_output = executar_lote()
    print(final_output)
