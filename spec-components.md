# ESPECIFICAÇÃO DE COMPONENTES (FRONTEND STREAMLIT)
## Design System Itaú Unibanco v2025

---

# VISÃO GERAL

Este documento define como o produto deve ser apresentado no frontend (Streamlit) seguindo 100% as especificações do Design System Itaú Unibanco.

O objetivo do frontend é:

- Traduzir recomendações complexas em decisões simples
- Tornar o contexto do cliente visível antes da recomendação
- Permitir ação explícita (gerar recomendação)
- Garantir consistência com a identidade visual Itaú
- Assegurar acessibilidade WCAG AA

---

# PRINCÍPIOS DE UX - ITAÚ DESIGN LANGUAGE

1. **Clareza sobre Complexidade** - Design direto, sem excesso de informação
2. **Ação sobre Informação** - Guiar o usuário para decisão
3. **Contexto sobre Dados brutos** - Narrativa clara sobre os dados
4. **Consistência Itaú** - Alinhado com 67 componentes do design system
5. **Acessibilidade em primeiro lugar** - WCAG AA obrigatório
6. **Customer-centric** - Foco na jornada do cliente, não em dados

---

# DESIGN TOKENS — PALETA ITAÚ UNIBANCO

## CORES PRIMÁRIAS

| Token | Cor | Hex | Uso |
|-------|-----|-----|-----|
| `color-primary-600` | Laranja Itaú (Primário) | `#FF8C00` | Headers, CTAs, Links principais, Cards |
| `color-primary-500` | Laranja Itaú (Lighter) | `#FFA500` | Hover, Focus states |
| `color-primary-700` | Laranja Itaú (Darker) | `#E67E00` | Active states, Pressed |
| `color-secondary-600` | Branco Neutro | `#FFFFFF` | Fundo principal |
| `color-neutral-100` | Cinza 100 | `#F8F9FA` | Backgrounds suaves, Cards |
| `color-neutral-200` | Cinza 200 | `#E7E8EB` | Borders, Dividers |
| `color-neutral-500` | Cinza 500 | `#71747C` | Texto secundário |
| `color-neutral-900` | Cinza 900 | `#1A1D23` | Texto principal |

## CORES SEMÂNTICAS

| Estado | Cor | Hex | Uso |
|--------|-----|-----|-----|
| `color-success-500` | Verde (Sucesso) | `#28A745` | Recomendações positivas, Gains |
| `color-success-50` | Verde (Fundo) | `#E8F5E9` | Background para success |
| `color-warning-500` | Amarelo (Alerta) | `#FFC107` | Atenção, Moderado |
| `color-warning-50` | Amarelo (Fundo) | `#FFF8E1` | Background para warning |
| `color-error-500` | Vermelho (Erro) | `#DC3545` | Negativo, Riscos |
| `color-error-50` | Vermelho (Fundo) | `#FFEBEE` | Background para erro |
| `color-info-500` | Azul Claro (Info) | `#0288D1` | Informações, Insights |
| `color-info-50` | Azul Claro (Fundo) | `#E1F5FE` | Background para info |

## CORES DE ALOCAÇÃO

Para acompanhar alocações de portfolio (renda fixa, variável, etc):

| Classe | Cor | Hex | Uso |
|--------|-----|-----|-----|
| `color-asset-fixed` | Verde Escuro | `#2E8B5A` | Renda Fixa |
| `color-asset-variable` | Roxo | `#7C3AED` | Renda Variável |
| `color-asset-international` | Azul Oceano | `#0284C7` | Internacional |
| `color-asset-money-market` | Cinza Azulado | `#64748B` | Liquidez |

---

# TIPOGRAFIA — FONTE ITAÚ

Font Stack: `"Segoe UI", -apple-system, BlinkMacSystemFont, "Helvetica Neue", sans-serif`

## Escalas de Tipografia

| Função | Font Size | Font Weight | Line Height | Letter Spacing |
|--------|-----------|-------------|-------------|-----------------|
| `heading-1` | 32px | 700 (Bold) | 40px | -0.5px |
| `heading-2` | 28px | 700 (Bold) | 36px | -0.5px |
| `heading-3` | 24px | 600 (Semibold) | 32px | -0.25px |
| `heading-4` | 20px | 600 (Semibold) | 28px | 0px |
| `body-lg` | 18px | 400 (Regular) | 28px | 0.25px |
| `body-md` | 16px | 400 (Regular) | 24px | 0.25px |
| `body-sm` | 14px | 400 (Regular) | 20px | 0.25px |
| `caption` | 12px | 500 (Medium) | 16px | 0.25px |
| `overline` | 12px | 700 (Bold) | 16px | 0.5px |

### Exemplos de Uso

- **Heading 1**: Título principal da página (ex: "Recomendação Proativa")
- **Heading 3**: Títulos de seções (ex: "Contexto do Cliente")
- **Body MD**: Conteúdo principal, textos informativos
- **Caption**: Labels, dados pequenos, timestamps
- **Overline**: Tags, badges, labels em uppercase

---

# ESPAÇAMENTO — SISTEMA 4px GRID

Todos os espaçamentos devem seguir múltiplos de 4px:

| Token | Valor | Uso |
|-------|-------|-----|
| `spacing-1` | 4px | Espaçamento mínimo |
| `spacing-2` | 8px | Espaçamento micro |
| `spacing-3` | 12px | Espaçamento pequeno |
| `spacing-4` | 16px | Espaçamento padrão |
| `spacing-5` | 20px | Espaçamento médio |
| `spacing-6` | 24px | Espaçamento grande |
| `spacing-7` | 28px | Espaçamento XL |
| `spacing-8` | 32px | Espaçamento XXL |
| `spacing-10` | 40px | Espaçamento entre seções |

### Aplicações

- **Padding dentro de Cards**: `spacing-4` (16px)
- **Margin entre Cards**: `spacing-6` (24px)
- **Padding de Container**: `spacing-8` (32px)
- **Gap entre colunas**: `spacing-4` a `spacing-6`

---

# RAIO DE BORDA — BORDER RADIUS

| Token | Valor | Uso |
|-------|-------|-----|
| `radius-none` | 0px | Sem borda |
| `radius-sm` | 2px | Ícones, pequenos elementos |
| `radius-md` | 4px | Cards padrão, Inputs |
| `radius-lg` | 8px | Containers maiores |
| `radius-xl` | 12px | Modals, Popovers |
| `radius-full` | 9999px | Badges, Pills |

**Padrão Itaú**: Usar `radius-md` (4px) para cards e `radius-lg` (8px) para containers principais.

---

# COMPONENTES — ITAÚ DESIGN SYSTEM

## 1. BUTTON (Componente Principal)

### Variantes

#### Primary Button
```html
<button class="btn btn-primary">
  Gerar Recomendação
</button>
```
- **Background**: `color-primary-600` (Laranja #FF8C00)
- **Text**: Branco | `font-weight: 600`
- **Padding**: `spacing-3 spacing-5` (12px 20px)
- **Border Radius**: `radius-md` (4px)
- **Min Height**: 40px
- **Cursor**: pointer

**Estados**:
- Normal: `#FF8C00` (Laranja Itaú)
- Hover: `#E67E00` (Laranja Darker)
- Active/Pressed: `#E67E00` com 20% sombra interna
- Disabled: `color-neutral-200` com opacity 50%
- Loading: Spinner animado + disabled

#### Secondary Button
```html
<button class="btn btn-secondary">
  Ação Secundária
</button>
```
- **Background**: Transparent
- **Border**: 2px solid `color-primary-600`
- **Text**: `color-primary-600` | `font-weight: 600`
- **Padding**: `spacing-3 spacing-5`

**Estados**:
- Hover: Background `color-primary-50` (muito claro)
- Active: Background `color-primary-100` + Border `color-primary-700`

#### Tertiary/Ghost Button
- **Background**: Transparent
- **Text**: `color-primary-600`
- **No border**
- **Text decoration**: Underline on hover

---

## 2. CARD (Componente Principal para contexto)

```html
<div class="card card-context">
  <div class="card-header">
    <h4>Contexto do Cliente</h4>
  </div>
  <div class="card-body">
    <!-- Conteúdo -->
  </div>
</div>
```

### Estilos
- **Background**: `color-neutral-100` (#F8F9FA)
- **Border**: 1px solid `color-neutral-200`
- **Border Left Accent**: 4px solid `color-primary-600` (Laranja #FF8C00 - marca Itaú)
- **Border Radius**: `radius-md` (4px)
- **Padding**: `spacing-4` (16px)
- **Box Shadow**: `0 1px 3px rgba(0,0,0,0.08)`
- **Margin Bottom**: `spacing-6` (24px)

### Novo: Card de Identificação do Cliente
```html
<div class="card card-client-id">
  👤 Cliente: João Silva (ID: inv_12345)
</div>
```
- **Background**: `#FFF8E1` (Laranja muito claro)
- **Border Left**: 4px solid `color-primary-600` (#FF8C00)
- **Text**: "👤 Cliente:" em laranja bold + Nome em cinza escuro + ID em cinza
- **Padding**: `spacing-3` (12px)
- **Border Radius**: `radius-md` (4px)

### Variantes

#### Card Success (Recomendação positiva)
- **Border Left**: 4px solid `color-success-500`

#### Card Warning (Alerta/Atenção)
- **Border Left**: 4px solid `color-warning-500`

#### Card Error (Risco)
- **Border Left**: 4px solid `color-error-500`

#### Card Info (Informação)
- **Border Left**: 4px solid `color-info-500`

---

## 3. TAG / BADGE (Ações e Status)

```html
<span class="tag tag-success">Aumentar</span>
```

### Variantes

| Tipo | Background | Text | Font Weight | Padding |
|------|------------|------|-------------|---------|
| Success | `color-success-50` | `color-success-500` | 600 | spacing-2 spacing-3 |
| Warning | `color-warning-50` | `color-warning-500` | 600 | spacing-2 spacing-3 |
| Error | `color-error-50` | `color-error-500` | 600 | spacing-2 spacing-3 |
| Info | `color-info-50` | `color-info-500` | 600 | spacing-2 spacing-3 |
| Neutral | `color-neutral-100` | `color-neutral-900` | 600 | spacing-2 spacing-3 |

**Border Radius**: `radius-full` (9999px)
**Font Size**: `caption` (12px)

### Tags de Ação

```html
<span class="tag tag-action tag-action-buy">COMPRAR</span>
<span class="tag tag-action tag-action-sell">VENDER</span>
<span class="tag tag-action tag-action-hold">MANTER</span>
```

Específicas para recomendações:
- **Buy/Aumentar**: `color-success-50` bg, `color-success-500` text
- **Sell/Reduzir**: `color-error-50` bg, `color-error-500` text
- **Hold/Manter**: `color-info-50` bg, `color-info-500` text

---

## 4. INPUT / SELECTBOX (Seleção de Cliente)

```html
<select class="select select-primary">
  <option>Selecione um cliente...</option>
</select>
```

### Estilos
- **Background**: `color-secondary-600` (branco)
- **Border**: 1px solid `color-neutral-200`
- **Border Radius**: `radius-md` (4px)
- **Padding**: `spacing-3 spacing-4` (12px 16px)
- **Font Size**: `body-md` (16px)
- **Focus Border**: 2px solid `color-primary-600`
- **Focus Box Shadow**: `0 0 0 3px rgba(31, 119, 180, 0.1)`

### Estados
- **Focus**: Border `color-primary-600` + sombra azul clara
- **Error**: Border `color-error-500`
- **Disabled**: Background `color-neutral-100`, opacity 50%

---

## 5. DIVIDER / SEPARATOR

```html
<hr class="divider" />
```

- **Height**: 1px
- **Background**: `color-neutral-200`
- **Margin**: `spacing-6` (24px) top e bottom
- **Opacity**: 100%

---

## 6. CONTAINER / SECTION

```html
<div class="container container-main">
  <!-- Conteúdo -->
</div>
```

### Main Container
- **Max Width**: 1280px (desktop)
- **Padding**: `spacing-8` (32px)
- **Margin**: 0 auto
- **Background**: `color-secondary-600` (branco)

### Section Container
- **Border**: Optional (1px `color-neutral-200`)
- **Border Radius**: `radius-lg` (8px)
- **Padding**: `spacing-6` (24px)
- **Background**: `color-neutral-100`
- **Margin Bottom**: `spacing-10` (40px)

---

## 7. METRIC / KPI DISPLAY

```html
<div class="metric">
  <div class="metric-label">Renda Fixa</div>
  <div class="metric-value">70%</div>
</div>
```

### Estilos
- **Label Font**: `caption` (12px), `color-neutral-500`
- **Value Font**: `heading-4` (20px), `color-primary-600`, weight 700
- **Padding**: `spacing-4` (16px)
- **Background**: `color-secondary-600` ou `color-neutral-100`
- **Border**: 1px solid `color-neutral-200`
- **Border Radius**: `radius-md` (4px)

### Variantes
- **Positive**: Value em `color-success-500`
- **Negative**: Value em `color-error-500`
- **Neutral**: Value em `color-neutral-900`

---

## 8. ALERT / INFO BOX

```html
<div class="alert alert-info">
  Clique no botão acima para processar as notícias
</div>
```

### Variantes

| Tipo | Background | Border Left | Icon | Text Color |
|------|------------|-------------|------|------------|
| Info | `color-info-50` | `color-info-500` | ℹ️ | `color-info-500` |
| Success | `color-success-50` | `color-success-500` | ✅ | `color-success-500` |
| Warning | `color-warning-50` | `color-warning-500` | ⚠️ | `color-warning-500` |
| Error | `color-error-50` | `color-error-500` | ❌ | `color-error-500` |

**Padding**: `spacing-4` (16px)
**Border Radius**: `radius-md` (4px)
**Border Left Width**: 4px
**Font Size**: `body-sm` (14px)
**Margin**: `spacing-6` (24px) bottom

---

## 9. SPINNER / LOADING STATE

```html
<div class="spinner spinner-primary"></div>
<span>⏳ Processando...</span>
```

- **Color**: `color-primary-600`
- **Size**: 24px (padrão), 32px (grande)
- **Animation**: Rotação linear 1s infinito
- **Stroke Width**: 2-3px

---

## 10. EXPANDABLE / COLLAPSIBLE (Explicações)

```html
<div class="expander">
  <button class="expander-trigger">
    📰 Notícia #1
    <span class="expander-icon">▼</span>
  </button>
  <div class="expander-content">
    <!-- Conteúdo colapsado -->
  </div>
</div>
```

### Estilos
- **Trigger Background**: `color-neutral-100`
- **Trigger Padding**: `spacing-4` (16px)
- **Trigger Font**: `body-md`, weight 600
- **Trigger Hover**: Background `color-neutral-200`
- **Content Padding**: `spacing-4` (16px)
- **Content Background**: `color-secondary-600`
- **Border**: 1px solid `color-neutral-200`
- **Border Radius**: `radius-md` (4px)
- **Icon Transition**: Rotate 180° on open
- **Margin Bottom**: `spacing-4` (16px)

---

# ÍCONES - ITAÚ ICON SYSTEM

Ícones recomendados (usar Font Awesome ou sistema de ícones da marca):

| Uso | Descrição |
|-----|-----------|
| Perfil do Cliente | Ícone de perfil/usuário |
| Portfolio | Ícone de pasta/portfólio |
| Momento de Vida | Ícone de calendário/data |
| Ação Gerar | Ícone de play/foguete |
| Resultado | Ícone de sucesso/checkmark |
| Resumo Executivo | Ícone de gráfico/dados |
| Recomendação | Ícone de alvo/objetivo |
| Notícias | Ícone de jornal/news |
| Justificativa | Ícone de lâmpada/ideia |
| Alertas | Ícone de aviso/alerta |
| Info | Ícone de informação |
| Sucesso | Ícone de checkmark |
| Erro | Ícone de x/erro |
| Loading | Ícone de carregamento |

**Tamanho**: 
- Inline: 16px
- Header: 24px
- Large: 32px

**Cor**: Herdar cor do texto ou usar `color-primary-600` para destaques

---

# LAYOUT — GRID SYSTEM

### Desktop (≥1024px)
- **Max Width**: 1280px
- **Margin**: 0 auto
- **Padding**: 32px

### Tablet (768px - 1023px)
- **Max Width**: 100% - 32px
- **Padding**: 24px

### Mobile (<768px)
- **Max Width**: 100%
- **Padding**: 16px
- **Stack vertical**: Sim

### Columns
- Use `st.columns()` com proporções explícitas
- Gap padrão: `spacing-6` (24px)
- Mínimo 2 colunas no desktop, 1 no mobile

---

# FLUXO DA APLICAÇÃO

O frontend deve seguir um fluxo sequencial e explícito:

## 1. SIDEBAR - Cliente Selection
- Componente: Select (Dropdown)
- Style: `select select-primary`
- Label: "Seleção de Cliente"
- Option Format: `{Nome} ({Perfil})`

## 2. MAIN - Contexto
Seções com Cards:
- **Perfil do Cliente** - Card com métrica
- **Portfolio Atual** - Cards com métricas + divisor por classe
- **Principais Posições** - Card com lista

Tipografia: `heading-3` para títulos, `body-md` para conteúdo

## 3. MAIN - Ação
- **Botão**: `btn btn-primary` (full width recomendado)
- **Info Box**: `alert alert-info`
- Padding: `spacing-6` entre seções

## 4. MAIN - Resultado
Aparecer somente após clique no botão com Spinner durante processamento

Seções (em ordem):
1. **Resumo Executivo** - Card info
2. **Recomendação Principal** - Card success/warning/error (baseado em ação)
3. **Notícias Utilizadas** - Expandable com card info
4. **Justificativa** - Lista numerada
5. **Alertas** - Card error para cada alerta
6. **Footer** - Timestamp + próximos passos

---

# COMPORTAMENTO DA APLICAÇÃO

- Trocar cliente limpa recomendações anteriores
- Botão sempre gera novo cálculo (sem cache na V0)
- Exibir Spinner com "Processando..." durante processamento
- Não persistir estado entre sessões
- Validar entrada (cliente obrigatório)
- Tratar erros com `alert alert-error`

---

# HIERARQUIA VISUAL - PRIORIDADE

Ordem de importância visual:

1. Botão de ação ("Gerar Recomendação") - Alta prioridade
2. Recomendação principal (cor destacada) - Alta prioridade
3. Resumo executivo - Média prioridade
4. Contexto do cliente (cards) - Média prioridade
5. Portfolio - Prioridade normal
6. Notícias/Justificativa - Prioridade normal
7. Detalhes (expandable) - Baixa prioridade

---

# ACESSIBILIDADE — WCAG AA COMPLIANCE

Obrigatório seguir:

1. **Contraste**: Razão mínima 4.5:1 para texto normal, 3:1 para texto grande
2. **Focus**: Toda interação deve ter focus state visível
3. **Labels**: Todo input deve ter label associado
4. **ARIA**: Use `aria-label`, `aria-describedby` quando necessário
5. **Keyboard**: Navegação full keyboard (Tab, Enter, Space)
6. **Semântica HTML**: Use `<button>`, `<label>`, `<h1>-<h6>`, etc.
7. **Color Alone**: Não usar cor como único identificador (use ícones também)
8. **Alt Text**: Descrições em imagens/ícones quando necessário

### Checklist
- [ ] Teste com screen readers
- [ ] Teste navegação apenas com teclado
- [ ] Validar contraste com https://webaim.org/resources/contrastchecker/
- [ ] Testar com Lighthouse (accessibility audit)

---

# REGRAS IMPORTANTES

FAZER:
- Usar cores semânticas (verde=sucesso, vermelho=erro)
- Manter espaçamento consistente (múltiplos de 4px)
- Usar tipografia da escala definida
- Incluir loading states em operações assíncronas
- Fornecer feedback visual para todas as ações

NÃO FAZER:
- Nunca mostrar JSON bruto
- Nunca expor lógica interna do modelo
- Evitar jargão técnico (usar linguagem clara)
- Não usar cores sem apoio semântico
- Não quebrar espaçamento (ser consistente)
- Não desabilitar a navegação keyboard
- Não usar apenas cor para transmitir informação

---

# IMPLEMENTAÇÃO STREAMLIT — MAPEAMENTO

```python
# Cores
st.markdown(f'<span style="color: #1F77B4">Texto azul</span>', unsafe_allow_html=True)

# Buttons
st.button(label, type="primary")  # Azul Itaú
st.button(label, type="secondary")  # Outline

# Cards/Containers
st.container(border=True)

# Alerts
st.info(message)  # Info azul
st.success(message)  # Success verde
st.warning(message)  # Warning amarelo
st.error(message)  # Error vermelho

# Spacing
st.divider()  # Linha cinza

# Columns
st.columns([prop1, prop2])  # Layout horizontal

# Typography (via st.markdown)
st.markdown('# Heading 1')  # heading-1 (32px)
st.markdown('### Heading 3')  # heading-3 (24px)
st.markdown('**Bold**')  # weight 600
st.markdown('Texto normal')  # body-md (16px)
```

---

# FUTURO (NÃO IMPLEMENTAR NA V0)

- Temas múltiplos (suportar 22+ marcas Itaú)
- Modo escuro (dark theme)
- Animações de transição
- Botão "executar recomendação"
- Simulação de carteira pós-rebalanceamento
- Histórico de recomendações
- Feedback do usuário
- Exportação em PDF
- Integração com APIs de execução

---

# REFERÊNCIAS

- **Itaú Design System**: 67 componentes, 2000+ variações, 329 ícones
- **Design Language**: Foco em customer-centric, acessibilidade WCAG AA
- **Grid**: 4px base unit system
- **Tipografia**: Segoe UI / System Font Stack
- **Cores**: Itaú Laranja (#FF8C00) como primária, semânticas para status
- **Branding**: Logo Itaú no sidebar, identificação clara do cliente

**Documentação**: Alinhado com Journey Modernization Program do Itaú (2024-2025)
**Status**: V2.1 — Paleta Laranja Implementada

---

# OBJETIVO FINAL

O usuário deve conseguir:

1. Entender rapidamente o contexto do cliente
2. Ver claramente o que precisa ser feito
3. Confiar na recomendação
4. Tomar decisão sem esforço adicional
5. Reconhecer imediatamente como interface do Itaú Unibanco
6. Acessar a interface com qualquer dispositivo/tecnologia assistiva  