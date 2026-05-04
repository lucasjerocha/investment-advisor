# Desafio ICTi - V0

## O Que Ja Existe

Esta versao do projeto implementa a base do fluxo de noticias:

- KB de noticias em `kbs/noticias.md`
- grafo 1 por noticia
- nos especializados por classe de ativo
- saida estruturada por `pressure`
- lote que junta as saidas das noticias para preparar o grafo 2
- grafo 2 MVP para demo de abertura de mercado, com entendimento_cliente, cruzamento_portfolio e decisao_envio
- frontend Streamlit interativo para visualizacao de recomendacoes

## Estrutura

```text
Desafio ICTi/
├── kbs/                        # Bases de conhecimento
│   ├── noticias.md
│   ├── perfil_investidor.json
│   ├── portfolio_atual.json
│   └── ...
├── produto/                    # Grafo 1, grafo 2, nos, prompts e lote
│   ├── primeiro_grafo.py
│   ├── segundo_grafo.py
│   ├── processar_lote.py
│   ├── nodes.py
│   └── prompts.py
├── utils/                      # Utilitarios
├── resultados/                 # Saidas futuras
├── spec-contexto.md            # Contexto de negocio
├── spec-components.md          # Especificacao do frontend
├── spec-AGENTS.md              # Diretrizes para specs
├── frontend.py                 # Aplicacao Streamlit
├── requirements.txt
└── README.md
```

## Como Rodar

Instalar dependencias:

```bash
pip install -r requirements.txt
```

**Rodar o grafo 1 em uma noticia:**

```bash
python -m produto.primeiro_grafo
```

**Rodar o lote completo:**

```bash
python -m produto.processar_lote
```

**Rodar a demo do grafo 2 para `inv_001`:**

```bash
python -m produto.segundo_grafo
```

**NOVO — Rodar o frontend Streamlit (RECOMENDADO):**

```bash
streamlit run frontend.py
```

> O frontend Streamlit e a forma recomendada de usar o sistema.
> Abre em `http://localhost:8501`

## Fluxo Atual

1. `utils.kb_noticias` le `kbs/noticias.md`.
2. `produto.primeiro_grafo` processa uma noticia por vez.
3. Os nos especialistas geram `pressure` estruturada.
4. `produto.processar_lote` coleta as saidas de todas as noticias.
5. A padronizacao de lote so faz `append`/juncao das saidas ja estruturadas.
6. `produto.segundo_grafo` roda `entendimento_cliente`, `cruzamento_portfolio` e `decisao_envio` para a demo.
7. `frontend.py` apresenta tudo de forma interativa e compreensivel.

## Frontend Streamlit

### Como Usar

1. Abra `http://localhost:8501`
2. Selecione um cliente no menu lateral
3. Revise o contexto (perfil, portfólio, restrições)
4. Clique em "Gerar Recomendação"
5. Analise o resultado com sugestões baseadas em notícias

### Features

- Seleção dinâmica de clientes
- Visualização de perfil e portfólio
- Geração de recomendações sob demanda
- Exibição estruturada de resultados
- Justificativas e evidências de noticias
- Alertas e avisos personalizados

Veja `spec-components.md` para detalhes completos da UX e layout.

## Nota

O grafo 2 ja existe como MVP de demo, mas ainda e uma primeira versao. Esta v0 serve para validar a extracao por noticia e a preparacao do pacote final de sinais. O frontend integra tudo de forma amigável para uso prático.
