# Investment Advisor — Análise de Investimentos com LLMs

[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-white?logo=streamlit)](https://streamlit.io)
[![LangGraph](https://img.shields.io/badge/langgraph-blue?logo=github)](https://github.com/langchain-ai/langgraph)
[![OpenAI API](https://img.shields.io/badge/openai-api-green)](https://openai.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## Sobre o Projeto

**Investment Advisor** é um sistema inteligente que monitora notícias financeiras, interpreta impactos de mercado com LLMs e gera recomendações personalizadas de investimento baseadas no perfil e portfólio do cliente.

O sistema valida a hipótese de que existe atraso mensurável na incorporação de notícias pelos mercados financeiros, permitindo gerar sinais de investimento **antes do ajuste completo de preços**.

### Problema Resolvido

- Sem sistema: Investidores não conseguem processar rapidamente múltiplas notícias financeiras
- Sem análise contextualizada: Recomendações genéricas não consideram perfil individual
- Com Investment Advisor: Análise automática de notícias + recomendações personalizadas

---

## Features Principais

### Core
- Processamento de Notícias — Pipeline automático com análise macroeconômica
- LLMs para Interpretação — OpenAI GPT com structured outputs (JSON)
- Análise por Classe de Ativo — Renda Fixa, Renda Variável, Criptos, Internacional
- Recomendações Personalizadas — Cruzamento com perfil + portfólio do cliente
- Decisão Inteligente de Envio — Valida timing e relevância antes de notificar
- Interface Streamlit — Dashboard profissional e responsivo

### Técnico
- LangGraph State Machine — Grafos com roteamento condicional
- Structured Outputs — JSON Schema validation com OpenAI
- Processamento em Batch — Lotes que rodam 1x por dia
- Knowledge Bases — Dados estruturados em JSON + Markdown
- Modular & Extensível — Fácil adicionar novas análises/regras

---

## Tech Stack

| Categoria | Tecnologia |
|-----------|-----------|
| **LLMs** | OpenAI GPT (chat_completion + structured outputs) |
| **Orquestração** | LangGraph (state machines) |
| **Frontend** | Streamlit |
| **Backend** | Python 3.9+ |
| **Data** | JSON + Markdown |
| **Design** | Professional Color System (Azul #1E40AF) |

---

## Pré-requisitos

- Python **3.9+**
- pip ou conda
- Chave de API da OpenAI (`OPENAI_API_KEY`)

---

## Instalação

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/investment-advisor.git
cd investment-advisor
```

### 2. Crie um ambiente virtual
```bash
# com venv
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate

# ou com conda
conda create -n investment-advisor python=3.9
conda activate investment-advisor
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Configure variáveis de ambiente
Crie um arquivo `.env` na raiz do projeto:

```env
OPENAI_API_KEY=sk-xxxxxxxxxxxxx
```

---

## Como Usar

### Modo 1: Frontend Streamlit (Recomendado)

```bash
streamlit run frontend.py
```

Abre em `http://localhost:8501`

**Fluxo:**
1. Selecione um cliente no menu lateral
2. Revise contexto (perfil, portfólio, restrições)
3. Clique "Gerar Recomendação"
4. Analise resultado com justificativa e evidências

### Modo 2: Pipeline Completo (Debug)

```bash
# Processa 1 notícia (teste)
python -m produto.primeiro_grafo

# Processa lote completo (pipeline full)
python -m produto.processar_lote

# Demo do Grafo 2 (todos os clientes)
python -m produto.segundo_grafo
```

---

## Estrutura do Projeto

```
investment-advisor/
├── produto/                       # Core de análise
│   ├── primeiro_grafo.py          # Grafo 1: Análise notícia
│   ├── segundo_grafo.py           # Grafo 2: Cruzamento + Decisão
│   ├── processar_lote.py          # Orquestrador
│   ├── nodes.py                   # Nós dos grafos
│   ├── prompts.py                 # Prompts Grafo 1
│   └── prompts_grafo2.py          # Prompts Grafo 2
├── utils/                         # Utilitários
│   ├── kb_noticias.py             # Carregador de noticias
│   ├── kb_clientes.py             # Contexto cliente
│   └── helpers.py                 # Funções auxiliares
├── kbs/                           # Knowledge Bases
│   ├── noticias.md
│   ├── perfil_investidor.json
│   ├── portfolio_atual.json
│   ├── life_moments.json
│   └── memoria_cliente.json
├── frontend.py                    # Interface Streamlit
├── openai_chat_completions.py     # Wrapper OpenAI
├── requirements.txt               # Dependências
├── .env                           # Vars ambiente (gitignored)
├── .gitignore
└── README.md
```

---

## Arquitetura

### Grafo 1: Análise Individual de Notícia

```
notícia → macro_analysis → classify_asset_class
                             ↓
                    ┌────────┼────────┬────────┐
                    ↓        ↓        ↓        ↓
              renda_fixa  renda_var criptos  internacional
                    ↓        ↓        ↓        ↓
                    └────────┼────────┴────────┘
                             ↓
                  padronizacao_noticia
                             ↓
                       pressure (JSON)
```

### Grafo 2: Cruzamento + Decisão

```
cliente_contexto ─┐
pressures        ├─→ cruzamento_portfolio → decisao_envio → recomendacao
portfolio_atual  │
saldo_parado ────┘
```

---

## Estrutura de Dados

### Pressure (Output Grafo 1)

```json
{
  "classe": "renda_variavel",
  "subtipo": "bancos",
  "ativo": "ITUB4",
  "direcao": "alta",
  "forca": 0.85,
  "drivers": ["lucro acima de expectativa"],
  "trace": {
    "resumo": "Banco anuncia lucro recorde...",
    "tipo": "micro",
    "noticias": ["news_1"]
  }
}
```

### Recomendação (Output Grafo 2)

```json
{
  "investor_id": "inv_001",
  "recomendacao_candidata": {
    "tipo": "compra_unica",
    "foco_principal": "Renda Variável",
    "ativo_principal": "ITUB4",
    "acao_principal": "comprar",
    "intensidade": "moderada"
  }
}
```

---

## Design System

- **Cor Primária**: Azul Profissional `#1E40AF`
- **Tipografia**: Segoe UI
- **Acessibilidade**: WCAG AA
- **Componentes**: 67+ elementos

---

## Roadmap

### V0 (Atual)
- Core dos grafos funcionando
- Estrutura de pressures definida
- Pipeline notícia → recomendação
- Frontend Streamlit completo
- Design System profissional

### V1 (Próximo)
- Integração life moments avançada
- Backtesting de hipótese
- Múltiplas fontes de notícias
- API REST
- Dashboard analytics

---

## Contribuições

Contribuições são bem-vindas!

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/NovaFeature`)
3. Commit (`git commit -m 'Add NovaFeature'`)
4. Push (`git push origin feature/NovaFeature`)
5. Abra um Pull Request

---

## Licença

MIT License — Veja [LICENSE](LICENSE) para detalhes.

---

## Autor

**Lucas**
- GitHub: [@seu-usuario](https://github.com/seu-usuario)

---

## Suporte

Encontrou um problema?

1. Verifique a chave da API (`.env`)
2. Confirme as dependências (`pip install -r requirements.txt`)
3. Veja os logs do Streamlit
4. Abra uma [issue](https://github.com/seu-usuario/investment-advisor/issues)

---

**Versão**: 0.1.0 | **Atualizado**: 2026-05-23
- Justificativas e evidências de noticias
- Alertas e avisos personalizados

Veja `spec-components.md` para detalhes completos da UX e layout.

## Nota

O grafo 2 ja existe como MVP de demo, mas ainda e uma primeira versao. Esta v0 serve para validar a extracao por noticia e a preparacao do pacote final de sinais. O frontend integra tudo de forma amigável para uso prático.
