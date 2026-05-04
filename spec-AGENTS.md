# ESPECIFICAÇÃO DO AGENTE — GESTÃO DE CONTEXTO E ESPECIFICAÇÕES DO PROJETO

## Objetivo

Manter os arquivos de especificação sempre atualizados com o contexto e decisões do projeto:

- **`spec-contexto.md`** — Contexto de negócio, problema, proposta de valor, hipóteses
- **`spec-components.md`** — Especificação do frontend (componentes, layout, fluxo UX)
- **`FRONTEND_GUIA.md`** — Instruções de setup, configuração e uso da aplicação
- **`spec-AGENTS.md`** (este arquivo) — Diretrizes para manter as outras specs coerentes

O foco NÃO é código. O foco é entendimento e planejamento do projeto.

---

## Quando atualizar o contexto (`spec-contexto.md`)

Atualize apenas quando houver:

1. Definição ou mudança no problema
2. Nova hipótese de produto ou solução
3. Decisão relevante (ex: público-alvo, abordagem, modelo)
4. Mudança de direção ou escopo
5. Refinamento importante de uma ideia existente

---

## Quando atualizar componentes (`spec-components.md`)

Atualize quando houver:

1. Nova seção/feature no frontend
2. Mudança no fluxo de interação do usuário
3. Alteração nos princípios de UX
4. Novo componente Streamlit ou padrão visual
5. Ajuste no layout ou hierarquia visual

Mantenha sincronizado com a implementação em `frontend.py`.

---

## Quando atualizar onboarding (`FRONTEND_GUIA.md`)

Atualize quando houver:

1. Mudança no setup ou instalação (novo requisito, pacote, etc)
2. Alteração nas variáveis de ambiente (novos `.env`, chaves, configs)
3. Nova etapa no fluxo de uso (novo cliente, novo botão, novo resultado)
4. Mudança em endpoints ou URL de acesso
5. Novas instruções de troubleshooting ou boas práticas

Mantenha prático e focado em **como usar**, não em **como funciona internamente**.

---

## Quando NÃO atualizar

Não atualizar em casos de:

- Discussões exploratórias sem conclusão
- Ideias descartadas rapidamente
- Ajustes técnicos ou refactoring
- Repetições ou redundâncias
- Mudanças cosméticas menores

---

## Como atualizar

Os arquivos de especificação devem ser **sempre reescritos** de forma estruturada e consolidada.

Nunca apenas adicionar texto no final.

Sempre manter clareza, remover redundâncias e garantir coerência entre docs.

---

## Estrutura obrigatória do `spec-contexto.md`

```md
# Contexto do Projeto

## Problema
Descrição clara do problema que está sendo resolvido.

## Proposta de Valor
Como o projeto resolve esse problema.

## Hipóteses Atuais
Principais ideias ou suposições que guiam o projeto.

## Decisões
Lista de decisões relevantes tomadas até agora.

## Evolução
Resumo das mudanças importantes na direção do projeto ao longo do tempo.

## Em Aberto
Pontos ainda não definidos ou dúvidas importantes.
```

---

## Estrutura obrigatória do `spec-components.md`

```md
# SPEC — COMPONENTS (FRONTEND STREAMLIT)

## Visão Geral
O que é o frontend e qual o objetivo.

## Princípios de UX
Valores guia da interface (clareza, ação, contexto, etc).

## Fluxo da Aplicação
Ordem sequencial de interação do usuário.

## Estrutura da Tela
Breakdown de seções: sidebar, main, etapas, componentes.

## Comportamento da Aplicação
Como o sistema responde a interações.

## Componentes Streamlit
Quais components Streamlit são usados e como.

## Hierarquia Visual
Prioridade de exibição de informações.

## Regras Importantes
Constraints e proibições.

## Futuro (NÃO IMPLEMENTAR NA V0)
Features planejadas para versões futuras.
```

---

## Checklist de Coerência

Antes de finalizar atualizações, verifique:

- [ ] `spec-contexto.md` reflete o problema e solução atuais?
- [ ] `spec-components.md` está alinhado com a proposta de valor?
- [ ] `FRONTEND_GUIA.md` descreve corretamente como usar?
- [ ] Frontend (`frontend.py`) segue a spec de components?
- [ ] Setup e variáveis de ambiente no guia estão atualizados?
- [ ] Não há contradições entre os arquivos?
- [ ] Linguagem e tom são consistentes?
- [ ] Termos técnicos são definidos de forma clara?
- [ ] Exemplos estão atualizados?

---

## Manutenção Periódica

- Revisar specs **após cada sprint** ou milestone
- Atualizar componentes **antes de implementar** novas features
- Validar que código reflete a spec publicada
- Remover seções obsoletas ou desatualizadas

---

## Referências Entre Docs

- `spec-contexto.md` → Define O QUÊ
- `spec-components.md` → Define COMO (interface)
- `FRONTEND_GUIA.md` → Define COMO USAR (onboarding)
- `frontend.py` → Implementa COMO (código)
- `spec-AGENTS.md` → Garante coerência entre todos
