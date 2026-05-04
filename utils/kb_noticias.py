from pathlib import Path


def carregar_noticias(caminho="kbs/noticias.md"):
    texto = Path(caminho).read_text(encoding="utf-8")
    blocos = [bloco.strip() for bloco in texto.split("\n\n\n") if bloco.strip()]

    noticias = []
    for bloco in blocos:
        titulo = ""
        conteudo = []
        for linha in bloco.splitlines():
            if linha.startswith("Title:"):
                titulo = linha.replace("Title:", "", 1).strip()
            elif linha.startswith("Content:"):
                continue
            else:
                conteudo.append(linha.strip())

        noticias.append(
            {
                "title": titulo,
                "content": " ".join(parte for parte in conteudo if parte),
            }
        )

    return noticias
