# Contexto do Projeto

## Problema

O projeto parte da hipotese de que o mercado nao e perfeitamente eficiente no curto prazo.

Apesar da teoria de mercados eficientes sugerir que os precos refletem instantaneamente toda a informacao disponivel, existem evidencias teoricas e empiricas de atrasos na incorporacao de novas informacoes, causados por fatores como:

- Limitacoes de atencao dos investidores
- Complexidade de interpretacao de noticias
- Tempo de reacao do mercado

Hipotese principal:

H1 - Existe um atraso mensuravel entre a publicacao de noticias financeiras e o ajuste completo dos precos dos ativos, permitindo previsibilidade de curto prazo.

---

## Proposta de Valor

Criar um sistema que:

- Monitora noticias financeiras
- Interpreta o impacto dessas noticias com LLMs
- Gera sinais de mercado
- Traduz esses sinais em recomendacoes e realocacoes acionaveis para a carteira do cliente

Objetivo final: gerar recomendacoes e realocacoes proativas de investimento antes do ajuste completo de precos.

---

## Hipoteses Atuais

- Noticias impactam precos com atraso em alguns cenarios
- Esse atraso e maior em eventos complexos ou pouco intuitivos
- LLMs sao uteis para classificar sinais macro e de classe de ativo
- O problema deve ser separado em extracao por noticia e consolidacao em lote
- Personalizacao (perfil + carteira) aumenta o valor da recomendacao/realocacao
- A alocacao recomendada deve viver dentro do perfil do investidor, nao em uma KB separada

---

## Inputs do Sistema

O sistema roda em batch (1x por dia) apos o fechamento do mercado com os seguintes inputs:

- Carteira do cliente (ativos + pesos) (KB de memoria)
- Perfil do investidor com alocacao recomendada embutida (KB de memoria)
- Alocacao atual do cliente (KB de memoria)
- Noticias financeiras (KB de noticias)
- Preferencia de timing do cliente (explcita ou inferida)
- Life moments (eventos relevantes do cliente)
- Knowledge Base de memoria e noticias

---

## Outputs do Sistema

- Sugestao de realocacao de carteira
- Recomendacoes sobre saldo parado
- Explicacao (reasoning) da recomendacao/realocacao
- Pacote estruturado de `pressures` para alimentar o grafo 2
- Interface proativa para o cliente (via frontend)

---

## Decisoes

- Uso de LLMs para interpretacao de noticias
- Sistema orientado a sinais de mercado (nao apenas dados estruturados)
- Execucao em batch (nao tempo real, neste momento)
- Interface inicial via Streamlit
- Arquitetura baseada em LangGraph (conforme `arquitetura_demo.png`)
- V0 atual separa extracao por noticia do lote consolidado
- A padronizacao oficial da v0 e deterministica e apenas junta sinais ja estruturados
- O grafo 2 ja existe como MVP de demo
- A referencia de alocacao recomendada vive no `perfil_investidor`

---

## Arquitetura V0

```mermaid
flowchart TD
    A[kbs/noticias.md] --> B[utils.kb_noticias.carregar_noticias]
    B --> C[produto.processar_lote]

    C --> D[grafo 1 por noticia]
    D --> E[macro_analysis]
    E --> F[classify_asset_class]
    F --> G{classes acionadas}

    G --> H[renda_fixa_analysis]
    G --> I[renda_variavel_analysis]
    G --> J[criptos_analysis]
    G --> K[internacional_analysis]

    H --> L[padronizacao_noticia]
    I --> L
    J --> L
    K --> L

    L --> M[lista de pressures por noticia]
    M --> N[append em lote]
    N --> O[padronizacao_lote]
    O --> P[output estruturado para grafo 2]
```

```mermaid
flowchart TD
    A1[contexto do cliente] --> B1[entendimento_cliente]
    B1 --> C1[cruzamento_portfolio]
    D1[pressures consolidadas] --> C1
    E1[portfolio_atual] --> C1
    C1 --> F1[decisao_envio]
    F1 --> G1[saida final da demo]
```

### Leitura do Desenho

- A KB de noticias alimenta o lote.
- O lote executa o grafo 1 uma vez por noticia.
- O grafo 1 faz macro, classificacao e nos especialistas por classe.
- A padronizacao por noticia so organiza o que veio dos nos.
- O lote faz `append` do que foi produzido.
- A padronizacao de lote so devolve o pacote final pronto para o grafo 2.
- O grafo 2 usa entendimento do cliente, cruzamento com o portfolio e pressures consolidadas antes da decisao final de envio.
