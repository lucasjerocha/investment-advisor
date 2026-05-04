"""
GUIA DE USO - FRONTEND STREAMLIT

Instruções para usar a aplicação interativa de recomendações de investimento.
"""

# SETUP INICIAL

## 1. Instalar Dependências

```bash
pip install -r requirements.txt
```

Isso instalará:
- Streamlit (para a interface)
- OpenAI (para os LLMs)
- LangGraph (para os grafos)
- Pandas, NumPy (para dados)
- E outras dependências

## 2. Configurar Variáveis de Ambiente

Crie um arquivo `.env` com:

```
OPENAI_API_KEY=seu_token_aqui
```

# RODAR O FRONTEND

```bash
streamlit run frontend.py
```

Abre automaticamente em:
```
http://localhost:8501
```

Press `CTRL+C` para parar o servidor.

---

# FLUXO DE USO

## Etapa 1: Seleção do Cliente

1. No menu lateral esquerdo, veja a lista de clientes disponíveis
2. Cada cliente mostra: `Nome (Perfil)`
3. Selecione um cliente no dropdown

**Exemplo:**
```
João Silva (conservador)
Maria Oliveira (moderado)
Carlos Pereira (arrojado)
```

## Etapa 2: Revisar Contexto

Após selecionar o cliente, a aplicação exibe automaticamente:

### Seção 1: Perfil do Cliente
- Nome
- Perfil (conservador, moderado, arrojado, agressivo)
- Objetivo (preservação, equilíbrio, crescimento, maximização)
- Horizonte de investimento (anos)
- Tolerância de risco
- Volatilidade máxima aceitável

### Seção 2: Portfólio Atual
- **Alocação por Classe** (Renda Fixa, Renda Variável, Cripto, Internacional)
  - Mostra percentual atual de cada classe
- **Principais Posições** (Top 5 ativos)
  - Mostra ticker, classe e percentual

### Seção 3: Contexto do Cliente
- Resumo qualitativo da situação do cliente
- Momento de vida ou eventos relevantes

## Etapa 3: Gerar Recomendação

1. Revise todo o contexto
2. Clique no botão grande **"Gerar Recomendação"**
3. Aguarde o processamento (pode levar alguns segundos)

Durante o processamento, aparece:
```
Processando notícias e analisando impacto...
```

## Etapa 4: Analisar Resultado

Após gerar, a aplicação exibe (nesta ordem):

### 4.1 Resumo Executivo
- **Cenário:** Contexto (abertura de mercado, etc)
- **Mercado:** Resumo do cenário macroeconômico
- **Cliente:** Síntese da situação/contexto do cliente

### 4.2 Recomendação Principal
A recomendação é exibida em formato claro:

```
[AÇÃO] TICKER (Intensidade)
"Justificativa curta e acionável"
```

**AÇÃO** pode ser:
- **AUMENTAR** / COMPRAR — Sinal positivo
- **REDUZIR** / VENDER — Sinal negativo
- **MANTER** — Status quo
- **USAR_SALDO** — Aproveitar saldo parado

**Intensidade:**
- Alta — Ação urgente
- Média/Moderada — Campo relevante
- Baixa — Monitorar

### 4.3 Notícias Utilizadas
- Lista de notícias que fundamentaram a recomendação
- Expandir cada uma para ver:
  - Classe de ativo afetada
  - Subtipo (ex: taxa de juros, dividendos)
  - Resumo da notícia
  - Como afeta a recomendação

### 4.4 Justificativa
- Pontos numerados explicando a lógica
- Cada ponto é uma razão para a recomendação

### 4.5 Alertas
- Avisos importantes
- Restrições ou limitações
- Cenários de risco

---

# MUDANÇAS DE CLIENTE

Ao selecionar um novo cliente no dropdown:

1. Context anterior é limpo
2. Novo contexto é carregado
3. Recomendações anteriores desaparecem
4. Você precisa clicar novamente em "Gerar Recomendação"

---

# ESTRUTURA DAS RECOMENDAÇÕES

Cada recomendação segue o padrão:

```json
{
  "tipo": "realocacao | compra_unica | manter | usar_saldo_parado",
  "ativo_principal": "PETR4 | null",
  "acao_principal": "comprar | vender | reduzir | manter | usar_saldo",
  "descricao": "Explicação clara da ação",
  "intensidade": "baixa | moderada | alta"
}
```

---

# TROUBLESHOOTING

## "Erro ao gerar recomendação"

**Possíveis causas:**
1. API key inválida (verifique `.env`)
2. Sem conexão com OpenAI
3. Cliente selecionado não existe em `kbs/`

**Solução:**
- Verifique o arquivo `.env`
- Tente novamente
- Abra o console (F12) para ver erro completo

## Aplicação freezing

**Se estiver muito lenta:**
- Pode estar processando múltiplas notícias
- Aguarde (pode levar 30-60 segundos na primeira vez)
- Verifique conexão com internet

## Dados de cliente não aparecem

**Possíveis causas:**
1. Arquivo `kbs/perfil_investidor.json` faltando ou inválido
2. Cliente ID não existe em `kbs/portfolio_atual.json`

**Solução:**
- Verifique que ambos os arquivos existem
- Verifique que os `investor_id` coincidem entre arquivos

---

# PRÓXIMOS PASSOS (ROADMAP)

Funcionalidades planejadas para versões futuras:

- Exibição de contexto (Implementado)
- Geração de recomendações (Implementado)
- Botão "Executar Recomendação" (integração com broker) — Planejado
- Histórico de recomendações — Planejado
- Feedback do usuário — Planejado
- Simulação de cenários — Planejado
- Dashboard de performance — Planejado

---

# ARQUIVOS IMPORTANTES

| Arquivo | Função |
|---------|--------|
| `frontend.py` | Código principal do Streamlit |
| `spec-components.md` | Especificação de UX |
| `kbs/perfil_investidor.json` | Dados dos clientes |
| `kbs/portfolio_atual.json` | Carteiras atuais |
| `produto/segundo_grafo.py` | Lógica de recomendação |

---

# SUPORTE

Para dúvidas ou bugs:
1. Verifique o console (F12 no navegador)
2. Revise o arquivo `.env`
3. Confirme que todos os KBs estão carregados
4. Teste com o cliente `inv_001` (mais completo)

---

**Versão:** 0.1  
**Data:** 02/05/2026
