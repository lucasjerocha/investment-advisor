"""
FRONTEND STREAMLIT - Desafio ICTi V0

Aplicação interativa para exibição de contexto de cliente 
e geração de recomendações baseadas em análise de notícias.

Segue spec-components.md para princípios de UX e layout.
"""

import streamlit as st
import json
from typing import Dict, Any
from datetime import datetime

from utils.kb_clientes import listar_investor_ids, montar_contexto_cliente, resumir_contexto_cliente
from produto.segundo_grafo import executar_segundo_grafo


# ============================================================================
# CONFIG INICIAL
# ============================================================================

st.set_page_config(
    page_title="Desafio ICTi - Recomendações de Investimento",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Design Tokens Itaú Unibanco
COLORS = {
    # Primários - LARANJA ITAÚ
    "primary-600": "#FF8C00",      # Laranja Itaú (Principal)
    "primary-500": "#FFA500",      # Laranja Lighter
    "primary-700": "#E67E00",      # Laranja Darker

    # Neutros
    "neutral-100": "#F8F9FA",      # Cinza claro
    "neutral-200": "#E7E8EB",      # Cinza borders
    "neutral-500": "#71747C",      # Cinza texto
    "neutral-900": "#1A1D23",      # Cinza escuro

    # Semânticos
    "success-500": "#28A745",      # Verde
    "success-50": "#E8F5E9",       # Verde fundo
    "warning-500": "#FFC107",      # Amarelo
    "warning-50": "#FFF8E1",       # Amarelo fundo
    "error-500": "#DC3545",        # Vermelho
    "error-50": "#FFEBEE",         # Vermelho fundo
    "info-500": "#0288D1",         # Azul info
    "info-50": "#E1F5FE",          # Azul info fundo

    # Alocação
    "asset-fixed": "#2E8B5A",      # Renda Fixa
    "asset-variable": "#7C3AED",   # Renda Variável
    "asset-international": "#0284C7",  # Internacional
}

# Estilos Itaú Design System — Design Profissional
st.markdown(f"""
<style>
    /* Root - Fonte e cores base */
    * {{
        font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, "Helvetica Neue", sans-serif;
        box-sizing: border-box;
    }}

    /* Background com gradiente sutil laranja */
    .main {{
        background: linear-gradient(135deg, #FFFBF5 0%, #FFF5E6 100%);
    }}

    body {{
        background: linear-gradient(135deg, #FFFBF5 0%, #FFF5E6 100%) !important;
        color: {COLORS['neutral-900']};
    }}

    /* Sidebar com gradiente */
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #FFF9F0 0%, #FFFBF5 100%);
    }}

    /* Remover fundo padrão */
    .stMainBlockContainer {{
        padding-top: 20px;
        background: transparent;
    }}

    /* ==================== TIPOGRAFIA ==================== */

    /* Heading 1 - 32px Bold */
    .titulo-principal {{
        font-size: 32px;
        font-weight: 700;
        color: {COLORS['primary-600']};
        line-height: 40px;
        letter-spacing: -0.5px;
        margin-bottom: 24px;
        margin-top: 0;
    }}

    /* Heading 2 - 28px Bold */
    .heading-2 {{
        font-size: 28px;
        font-weight: 700;
        color: {COLORS['primary-600']};
        line-height: 36px;
        letter-spacing: -0.5px;
        margin-bottom: 20px;
    }}

    /* Heading 3 - 24px Semibold */
    .heading-3 {{
        font-size: 24px;
        font-weight: 600;
        color: {COLORS['neutral-900']};
        line-height: 32px;
        letter-spacing: -0.25px;
        margin-bottom: 16px;
        margin-top: 24px;
    }}

    /* Body Large - 18px Regular */
    .body-lg {{
        font-size: 18px;
        font-weight: 400;
        line-height: 28px;
        letter-spacing: 0.25px;
    }}

    /* Body Medium - 16px Regular (padrão) */
    .body-md {{
        font-size: 16px;
        font-weight: 400;
        line-height: 24px;
        letter-spacing: 0.25px;
    }}

    /* Body Small - 14px Regular */
    .body-sm {{
        font-size: 14px;
        font-weight: 400;
        line-height: 20px;
        letter-spacing: 0.25px;
    }}

    /* Caption - 12px Medium */
    .caption {{
        font-size: 12px;
        font-weight: 500;
        line-height: 16px;
        letter-spacing: 0.25px;
        color: {COLORS['neutral-500']};
    }}

    /* Overline - 12px Bold */
    .overline {{
        font-size: 12px;
        font-weight: 700;
        line-height: 16px;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        color: {COLORS['neutral-500']};
    }}

    /* ==================== CARDS ==================== */

    .card-contexto {{
        background: linear-gradient(135deg, #FFFFFF 0%, #FFFBF5 100%);
        border: 1px solid #FFE4CC;
        border-left: 6px solid {COLORS['primary-600']};
        padding: 20px;
        border-radius: 8px;
        margin: 16px 0;
        box-shadow: 0 4px 12px rgba(255, 140, 0, 0.08);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }}

    .card-contexto::before {{
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: linear-gradient(90deg, transparent, {COLORS['primary-600']}, transparent);
        opacity: 0;
        transition: opacity 0.3s ease;
    }}

    .card-contexto:hover {{
        box-shadow: 0 8px 24px rgba(255, 140, 0, 0.15);
        transform: translateY(-2px);
        border-color: {COLORS['primary-600']};
    }}

    .card-contexto:hover::before {{
        opacity: 1;
    }}

    /* Card Success */
    .card-success {{
        border-left-color: {COLORS['success-500']};
        background-color: {COLORS['success-50']};
    }}

    /* Card Warning */
    .card-warning {{
        border-left-color: {COLORS['warning-500']};
        background-color: {COLORS['warning-50']};
    }}

    /* Card Error */
    .card-error {{
        border-left-color: {COLORS['error-500']};
        background-color: {COLORS['error-50']};
    }}

    /* Card Info */
    .card-info {{
        border-left-color: {COLORS['info-500']};
        background-color: {COLORS['info-50']};
    }}

    /* ==================== TAGS/BADGES ==================== */

    .tag-acao {{
        display: inline-block;
        padding: 8px 12px;
        border-radius: 9999px;
        font-weight: 600;
        margin-right: 12px;
        font-size: 12px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 8px;
    }}

    /* Tag Success - Aumentar/Comprar */
    .tag-aumentar {{
        background-color: {COLORS['success-50']};
        color: {COLORS['success-500']};
        border: 1px solid {COLORS['success-500']};
    }}

    /* Tag Error - Reduzir/Vender */
    .tag-reduzir {{
        background-color: {COLORS['error-50']};
        color: {COLORS['error-500']};
        border: 1px solid {COLORS['error-500']};
    }}

    /* Tag Info - Manter */
    .tag-manter {{
        background-color: {COLORS['info-50']};
        color: {COLORS['info-500']};
        border: 1px solid {COLORS['info-500']};
    }}

    /* Tag Neutral - Usar Saldo */
    .tag-usar-saldo {{
        background-color: {COLORS['neutral-100']};
        color: {COLORS['neutral-900']};
        border: 1px solid {COLORS['neutral-200']};
    }}

    /* ==================== INTENSIDADE ==================== */

    .intensidade-alta {{
        color: {COLORS['error-500']};
        font-weight: 700;
        font-size: 14px;
    }}

    .intensidade-media {{
        color: {COLORS['warning-500']};
        font-weight: 700;
        font-size: 14px;
    }}

    .intensidade-baixa {{
        color: {COLORS['neutral-500']};
        font-weight: 600;
        font-size: 14px;
    }}

    /* ==================== DIVIDERS ==================== */

    .divider {{
        border: none;
        border-top: 1px solid {COLORS['neutral-200']};
        margin: 24px 0;
    }}

    /* ==================== RESPONSIVE ==================== */

    @media (max-width: 768px) {{
        .titulo-principal {{
            font-size: 24px;
            line-height: 32px;
        }}

        .heading-3 {{
            font-size: 20px;
            line-height: 28px;
        }}

        .card-contexto {{
            padding: 12px;
            margin: 12px 0;
        }}
    }}
</style>
""", unsafe_allow_html=True)

# ============================================================================
# STATE MANAGEMENT
# ============================================================================

if "cliente_selecionado" not in st.session_state:
    st.session_state.cliente_selecionado = None

if "recomendacao" not in st.session_state:
    st.session_state.recomendacao = None

if "processando" not in st.session_state:
    st.session_state.processando = False


# ============================================================================
# SIDEBAR - DESIGN PROFISSIONAL ITAÚ
# ============================================================================

with st.sidebar:
    # Header profissional com gradiente laranja
    st.markdown("""
    <style>
        .itau-header {
            background: linear-gradient(135deg, #FF8C00 0%, #E67E00 100%);
            padding: 32px 20px;
            border-radius: 12px;
            margin: -20px -20px 32px -20px;
            text-align: center;
            box-shadow: 0 4px 12px rgba(255, 140, 0, 0.15);
        }

        .itau-logo {
            max-width: 100%;
            height: auto;
            margin-bottom: 16px;
            filter: brightness(1.05);
        }

        .itau-title {
            font-size: 18px;
            font-weight: 700;
            color: #FFFFFF;
            margin: 12px 0 8px 0;
            text-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }

        .itau-subtitle {
            font-size: 12px;
            color: rgba(255, 255, 255, 0.9);
            font-weight: 500;
            letter-spacing: 0.5px;
        }
    </style>

    <div class="itau-header">
        <img src="https://assets.b9.com.br/wp-content/uploads/2023/12/itau-nova-marca-1280x720.png"
             alt="Itaú Unibanco" class="itau-logo" style="max-width: 180px; margin-bottom: 16px;">
        <div class="itau-title">Recomendações e Realocações Proativas</div>
        <div class="itau-subtitle">Análise de Investimentos em cima de Notícias Financeiras</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 👤 Selecione seu Cliente")
    
    # Carregar lista de clientes com tratamento robusto de dados
    investor_ids = listar_investor_ids()
    clientes_options = {}
    clientes_info = {}  # Para guardar info completa do cliente

    for investor_id in investor_ids:
        contexto = montar_contexto_cliente(investor_id)

        # Extrair nome e perfil do perfil_investidor
        perfil_info = contexto.get("perfil_investidor", {})
        nome = perfil_info.get("nome", f"Cliente {investor_id.upper()}")
        perfil = perfil_info.get("perfil", "Padrão")

        # Format: "Nome do Cliente - Perfil"
        display_label = f"{nome} - {perfil.capitalize()}"
        clientes_options[display_label] = investor_id
        clientes_info[investor_id] = {"nome": nome, "perfil": perfil}

    cliente_label = st.selectbox(
        "Escolha um cliente:",
        options=list(clientes_options.keys()),
        key="cliente_selectbox",
        format_func=lambda x: x  # Mostra o label completo
    )
    
    if cliente_label:
        st.session_state.cliente_selecionado = clientes_options[cliente_label]
        # Limpar recomendação ao trocar de cliente
        st.session_state.recomendacao = None
    
    st.divider()
    st.markdown("### ℹ️ Sobre o Sistema")
    st.markdown("""
    Este sistema analisa notícias financeiras e gera recomendações ou realocações
    personalizadas baseadas no perfil e portfólio do seu cliente.
    
    **Processo:**
    1. Contexto do cliente é exibido
    2. Você clica em "Gerar Recomendação"
    3. Sistema processa notícias e cruza com carteira
    4. Resultado é apresentado com justificativa
    """)


# ============================================================================
# MAIN - ETAPA 1: CONTEXTO DO CLIENTE
# ============================================================================

if st.session_state.cliente_selecionado:

    # Header profissional com gradiente
    st.markdown("""
    <style>
        .header-container {{
            background: linear-gradient(135deg, #FF8C00 0%, #E67E00 50%, #FF8C00 100%);
            padding: 32px;
            border-radius: 12px;
            margin-bottom: 28px;
            box-shadow: 0 8px 32px rgba(255, 140, 0, 0.2);
            text-align: center;
        }}

        .header-title {{
            font-size: 36px;
            font-weight: 700;
            color: #FFFFFF;
            margin: 0;
            text-shadow: 0 2px 6px rgba(0,0,0,0.15);
            letter-spacing: -1px;
        }}

        .header-subtitle {{
            font-size: 14px;
            color: rgba(255,255,255,0.9);
            margin-top: 8px;
            font-weight: 500;
            letter-spacing: 0.5px;
        }}
    </style>

    <div class="header-container">
        <div class="header-title">📈 Recomendação e/ ou Realocação Proativa</div>
    </div>
    """, unsafe_allow_html=True)

    # Carregar contexto completo do cliente
    contexto_cliente = montar_contexto_cliente(st.session_state.cliente_selecionado)

    # Exibir card profissional de cliente
    perfil_info = contexto_cliente.get("perfil_investidor", {})
    nome_cliente = perfil_info.get("nome", f"Cliente {st.session_state.cliente_selecionado.upper()}")
    perfil_cliente = perfil_info.get("perfil", "Padrão")

    st.markdown(f"""
    <style>
        .client-card {{
            background: linear-gradient(135deg, #FF8C00 0%, #E67E00 100%);
            padding: 24px;
            border-radius: 12px;
            margin-bottom: 28px;
            box-shadow: 0 8px 24px rgba(255, 140, 0, 0.15);
            border: none;
        }}

        .client-card-content {{
            color: #FFFFFF;
        }}

        .client-name {{
            font-size: 22px;
            font-weight: 700;
            margin: 12px 0 8px 0;
            letter-spacing: -0.5px;
            text-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}

        .client-profile {{
            font-size: 13px;
            font-weight: 600;
            background: rgba(255,255,255,0.25);
            padding: 6px 12px;
            border-radius: 20px;
            display: inline-block;
            margin-top: 8px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}

        .client-id {{
            font-size: 11px;
            color: rgba(255,255,255,0.8);
            margin-top: 10px;
            font-family: 'Courier New', monospace;
        }}
    </style>

    <div class="client-card">
        <div style="font-size: 32px; margin-bottom: 4px;">👤</div>
        <div class="client-name">{nome_cliente}</div>
        <div class="client-profile">{perfil_cliente}</div>
        <div class="client-id">ID: {st.session_state.cliente_selecionado}</div>
    </div>
    """, unsafe_allow_html=True)
    perfil_info = contexto_cliente.get("perfil_investidor", {})
    life_info = contexto_cliente.get("life_moments", {})
    
    # Container de contexto
    with st.container(border=False):
        st.markdown('<h3 class="heading-3">📋 Contexto do Cliente</h3>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown('<div class="card-contexto">', unsafe_allow_html=True)
            st.markdown(f"**Perfil:** {perfil_info.get('perfil', 'N/A').capitalize()}")
            st.markdown(f"**Tolerância:** {perfil_info.get('tolerancia_risco', 'N/A').replace('_', ' ').title()}")
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="card-contexto">', unsafe_allow_html=True)
            st.markdown(f"**Horizonte:** {perfil_info.get('horizonte_anos', 'N/A')} anos")
            st.markdown(f"**Liquidez:** {perfil_info.get('liquidez_preferida', 'N/A').replace('_', ' ').title()}")
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col3:
            st.markdown('<div class="card-contexto">', unsafe_allow_html=True)
            st.markdown("**Life Moments:**")
            momento = life_info.get("momento_de_vida", "Informação não disponível")
            st.markdown(f"{momento}")
            st.markdown('</div>', unsafe_allow_html=True)
    
    st.divider()
    
    # Portfolio
    with st.container(border=False):
        st.markdown('<h3 class="heading-3">💼 Portfólio Atual</h3>', unsafe_allow_html=True)
        
        portfolio_info = contexto_cliente.get("portfolio_atual", {})
        alocacao = portfolio_info.get("alocacao_atual", {})
        posicoes = portfolio_info.get("posicoes", {})
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown("**Alocação por Classe:**")

            alocacao_recomendada = perfil_info.get("alocacao_recomendada", {})

            if alocacao:
                for classe, percentual in alocacao.items():
                    classe_label = classe.replace('_', ' ').title()
                    pct_display = f"{percentual*100:.1f}%" if isinstance(percentual, float) else percentual

                    # Buscar alocação recomendada para essa classe
                    rec = alocacao_recomendada.get(classe, [])
                    if isinstance(rec, list) and len(rec) == 2:
                        rec_display = f"{rec[0]*100:.0f}% - {rec[1]*100:.0f}%"
                    else:
                        rec_display = "N/A"

                    st.markdown(f"**{classe_label}**")
                    col_atual, col_rec = st.columns(2)
                    with col_atual:
                        st.metric("Atual", pct_display, label_visibility="collapsed")
                    with col_rec:
                        st.metric("Recomendado", rec_display, label_visibility="collapsed")
                    st.divider()
            else:
                st.info("Sem informações de alocação")
        
        with col2:
            st.markdown("**Principais Posições:**")
            
            top_tickers = []
            for classe, tickers in posicoes.items():
                if isinstance(tickers, dict):
                    for ticker, valor in tickers.items():
                        if isinstance(valor, (int, float)) and valor > 0:
                            top_tickers.append((ticker, valor, classe))
            
            top_tickers.sort(key=lambda x: x[1], reverse=True)
            
            if top_tickers:
                for ticker, valor, classe in top_tickers[:5]:
                    pct_display = f"{valor*100:.2f}%" if isinstance(valor, float) else valor
                    st.markdown(f"- **{ticker}** ({classe.replace('_', ' ').title()}) — {pct_display}")
            else:
                st.info("Sem posições registradas")
    
    st.divider()

    # ========================================================================
    # ETAPA 2: AÇÃO - BOTÃO GERAR RECOMENDAÇÃO
    # ========================================================================

    st.markdown('<h3 class="heading-3">🎯 Gerar Recomendação</h3>', unsafe_allow_html=True)
    
    # Botão estilizado com CSS profissional
    st.markdown("""
    <style>
        .cta-section {{
            background: linear-gradient(135deg, rgba(255, 140, 0, 0.05) 0%, rgba(230, 126, 0, 0.05) 100%);
            padding: 28px;
            border-radius: 12px;
            border: 2px solid #FFE4CC;
            margin: 20px 0;
        }}

        .cta-button {{
            display: inline-block;
            background: linear-gradient(135deg, #FF8C00 0%, #E67E00 100%);
            color: #FFFFFF;
            padding: 16px 32px;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 700;
            cursor: pointer;
            box-shadow: 0 8px 20px rgba(255, 140, 0, 0.3);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            text-shadow: 0 2px 4px rgba(0,0,0,0.1);
            letter-spacing: 0.5px;
        }}

        .cta-button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 12px 28px rgba(255, 140, 0, 0.4);
        }}

        .cta-button:active {{
            transform: translateY(0);
            box-shadow: 0 6px 16px rgba(255, 140, 0, 0.3);
        }}

        .cta-text {{
            color: #71747C;
            font-size: 13px;
            margin-top: 12px;
            line-height: 1.6;
        }}
    </style>

    <div class="cta-section">
        <p style="margin: 0 0 16px 0; color: #1A1D23; font-weight: 600; font-size: 15px;">Pronto para gerar a recomendação?</p>
        <p class="cta-text">
            Clique abaixo para processar as notícias financeiras mais recentes e gerar uma recomendação
            personalizada baseada no perfil e portfólio do seu cliente.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col_button, col_space = st.columns([1, 2])

    with col_button:
        gerar_button = st.button(
            "🚀 Gerar Recomendação",
            type="primary",
            use_container_width=True,
            key="btn_gerar_recomendacao",
            help="Processa notícias e gera recomendação personalizada"
        )
    
    # ========================================================================
    # ETAPA 3: RESULTADO
    # ========================================================================
    
    if gerar_button:
        st.session_state.processando = True
    
    if st.session_state.processando:
        with st.spinner("⏳ Processando notícias e analisando impacto..."):
            try:
                # Executar segundo grafo
                resultado_bruto = executar_segundo_grafo(st.session_state.cliente_selecionado)
                
                # Estruturar resultado para exibição no frontend
                resultado = {
                    "investor_id": st.session_state.cliente_selecionado,
                    "cenario": resultado_bruto.get("cenario", "abertura_do_mercado"),
                    "resumo_do_mercado": resultado_bruto.get("resumo_do_mercado", ""),
                    "resumo_do_cliente": resultado_bruto.get("resumo_do_cliente", ""),
                    "pressures_consideradas": resultado_bruto.get("pressures_consideradas", []),
                    "recomendacao_candidata": resultado_bruto.get("recomendacao_candidata", {}),
                    "evidencias_noticias": resultado_bruto.get("evidencias_noticias", []),
                    "justificativa": resultado_bruto.get("justificativa", []),
                    "alertas": resultado_bruto.get("alertas", []),
                }
                
                st.session_state.recomendacao = resultado
                st.session_state.processando = False
            except Exception as e:
                st.error(f"❌ Erro ao gerar recomendação: {str(e)}")
                st.info("**Dica:** Verifique se o OPENAI_API_KEY está configurado no arquivo `.env`")
                st.session_state.processando = False
    
    # Exibir resultado se existir
    if st.session_state.recomendacao:
        st.markdown("""
        <style>
            .result-header {{
                background: linear-gradient(135deg, #FF8C00 0%, #E67E00 100%);
                padding: 20px 24px;
                border-radius: 8px;
                margin: 24px 0;
                box-shadow: 0 6px 20px rgba(255, 140, 0, 0.15);
            }}

            .result-header-title {{
                color: #FFFFFF;
                font-size: 20px;
                font-weight: 700;
                margin: 0;
                text-shadow: 0 2px 4px rgba(0,0,0,0.1);
            }}
        </style>

        <div class="result-header">
            <h3 class="result-header-title">✅ Resultado da Análise</h3>
        </div>
        """, unsafe_allow_html=True)
        
        recom = st.session_state.recomendacao
        
        # Validar estrutura mínima
        if not recom or not isinstance(recom, dict):
            st.error("❌ Resultado inválido. Tente novamente.")
            st.stop()
        
        # Resumo executivo
        with st.container(border=True):
            st.markdown('<h4 class="heading-3" style="font-size: 20px; margin-top: 0;">📊 Resumo Executivo</h4>', unsafe_allow_html=True)
            
            cenario = recom.get("cenario", "Cenário desconhecido")
            resumo_mercado = recom.get("resumo_do_mercado", "Informação não disponível")
            resumo_cliente = recom.get("resumo_do_cliente", "Informação não disponível")
            
            st.markdown(f"**Cenário:** {cenario.replace('_', ' ').title()}")
            st.markdown(f"**Mercado:** {resumo_mercado if resumo_mercado else 'N/A'}")
            st.markdown(f"**Cliente:** {resumo_cliente if resumo_cliente else 'N/A'}")
        
        st.divider()
        
        # Recomendação principal
        if "recomendacao_candidata" in recom and recom["recomendacao_candidata"]:
            rec_candidata = recom["recomendacao_candidata"]

            with st.container(border=True):
                st.markdown('<h4 class="heading-3" style="font-size: 20px; margin-top: 0;">Recomendacao Principal</h4>', unsafe_allow_html=True)

                tipo = rec_candidata.get("tipo", "desconhecido")
                ativo = rec_candidata.get("ativo_principal", "")
                acao = rec_candidata.get("acao_principal", "")
                intensidade = rec_candidata.get("intensidade", "baixa")
                descricao = rec_candidata.get("descricao", "")

                # Gerar descrição clara baseada na AÇÃO (não no tipo)
                acao_lower = acao.lower() if acao else ""

                if acao_lower == "usar_saldo":
                    recomendacao_clara = f"Usar saldo parado em {ativo if ativo else 'oportunidade'}"
                elif acao_lower == "comprar":
                    recomendacao_clara = f"Comprar {ativo if ativo else 'ativo'}"
                elif acao_lower in ["aumentar", "reforcar"]:
                    recomendacao_clara = f"Aumentar posicao em {ativo if ativo else 'ativo'}"
                elif acao_lower == "vender":
                    recomendacao_clara = f"Vender {ativo if ativo else 'ativo'}"
                elif acao_lower == "reduzir":
                    recomendacao_clara = f"Reduzir posicao em {ativo if ativo else 'ativo'}"
                elif acao_lower == "manter":
                    recomendacao_clara = f"Manter posicao em {ativo if ativo else 'ativo'}"
                else:
                    recomendacao_clara = f"Acao em {ativo if ativo else 'ativo'}"

                # Mapear tag de ação
                tag_class = {
                    "comprar": "tag-aumentar",
                    "aumentar": "tag-aumentar",
                    "reforcar": "tag-aumentar",
                    "vender": "tag-reduzir",
                    "reduzir": "tag-reduzir",
                    "manter": "tag-manter",
                    "usar_saldo": "tag-usar-saldo",
                }.get(acao.lower() if acao else "", "tag-manter")

                # Intensidade visual
                intensidade_class = {
                    "alta": "intensidade-alta",
                    "media": "intensidade-media",
                    "moderada": "intensidade-media",
                    "baixa": "intensidade-baixa",
                }.get(intensidade.lower(), "intensidade-baixa")

                # Exibir recomendação clara em destaque
                st.markdown(f"### {recomendacao_clara}")

                # Detalhes em colunas
                col_acao, col_intensidade = st.columns(2)

                with col_acao:
                    acao_display = acao.upper() if acao else "ACAO"
                    st.markdown(f'<span class="tag-acao {tag_class}">{acao_display}</span>', unsafe_allow_html=True)

                with col_intensidade:
                    st.markdown(f'<span class="{intensidade_class}">Intensidade: {intensidade.capitalize()}</span>', unsafe_allow_html=True)

                st.divider()

                if descricao:
                    st.markdown(f"**Racional:** {descricao}")
        else:
            st.warning("Nenhuma recomendacao gerada neste momento.")
        
        st.divider()
        
        # Evidências e justificativa
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown('<h4 class="heading-3" style="font-size: 20px; margin-top: 0;">📰 Notícias Utilizadas</h4>', unsafe_allow_html=True)
            
            evidencias = recom.get("evidencias_noticias", [])
            if evidencias and isinstance(evidencias, list):
                for evidencia in evidencias:
                    if isinstance(evidencia, dict):
                        news_ids = evidencia.get("news_ids", [])
                        resumo = evidencia.get("resumo", "")
                        
                        label = ', '.join(news_ids)[:40] if news_ids else "Notícia"
                        
                        with st.expander(f"📰 {label}..."):
                            st.markdown(f"**Classe:** {evidencia.get('classe', 'N/A')}")
                            st.markdown(f"**Subtipo:** {evidencia.get('subtipo', 'N/A')}")
                            st.markdown(f"**Resumo:** {resumo}")
                            st.markdown(f"**Efeito:** {evidencia.get('efeito_na_recomendacao', 'N/A')}")
            else:
                st.info("Sem evidências de notícias")
        
        with col2:
            st.markdown('<h4 class="heading-3" style="font-size: 20px; margin-top: 0;">💡 Justificativa</h4>', unsafe_allow_html=True)
            
            justificativa = recom.get("justificativa", [])
            if justificativa and isinstance(justificativa, list):
                for i, ponto in enumerate(justificativa, 1):
                    st.markdown(f"{i}. {ponto}")
            else:
                st.info("Sem justificativa disponível")
            
            st.divider()

            st.markdown('<h4 class="heading-3" style="font-size: 20px; margin-top: 0;">⚠️ Alertas</h4>', unsafe_allow_html=True)
            
            alertas = recom.get("alertas", [])
            if alertas and isinstance(alertas, list):
                for alerta in alertas:
                    st.warning(alerta)
            else:
                st.success("✅ Nenhum alerta identificado")
        
        st.divider()
        
        # Footer
        st.markdown(f"*Análise gerada em {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}*")
        st.markdown("---")
        st.markdown("""
        ### 📌 Próximos Passos
        
        Esta recomendação é baseada na análise de notícias financeiras recentes e no perfil do seu cliente.
        
        - **Revisar** a recomendação com o cliente
        - **Executar** a ação se apropriado
        - **Monitorar** o desempenho após implementação
        """)

else:
    # Empty state
    st.markdown('<h1 class="titulo-principal">👋 Bem-vindo ao Desafio ICTi</h1>', unsafe_allow_html=True)

    st.markdown("""
    <h3 class="heading-3">Como Usar</h3>

    1. **Selecione um cliente** no menu à esquerda
    2. **Revise o contexto** (perfil, portfólio, restrições)
    3. **Clique em "Gerar Recomendação"**
    4. **Analise o resultado** com sugestões baseadas em notícias

    <h3 class="heading-3">O Sistema</h3>

    Este sistema integra:
    - Análise de notícias financeiras com LLM
    - Classificação por impacto em classes de ativo
    - Cruzamento com perfil e portfólio do cliente
    - Geração de recomendações acionáveis

    ---

    **Versão:** 0.1 | **Última atualização:** 02/05/2026
    """, unsafe_allow_html=True)
