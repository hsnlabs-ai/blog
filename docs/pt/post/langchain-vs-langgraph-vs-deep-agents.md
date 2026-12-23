---
title: "LangChain vs LangGraph vs Deep Agents: quando usar cada um em produção"
date: "2026-11-11"
category: Agentic AI
tags:
- langchain
- langgraph
- deep-agents
- architecture
- comparison
description: "Comparativo técnico de LangChain vs LangGraph e Deep Agents em produção no Brasil: escolha entre runtime determinístico, middleware ou harness completo."
author: Hugo S. Nascimento
image: assets/images/posts/langchain-vs-langgraph-vs-deep-agents/cover.webp
tldr: LangGraph, LangChain e Deep Agents formam camadas empilhadas, não rivais. Errar a camada queima meses ou injeta risco no ERP.
tldr_points:
- 'LangChain e Deep Agents compilam sobre o LangGraph: use middleware no WhatsApp e StateGraph em alçadas de NF-e e PIX.'
- O agente de GTM da LangChain roda ~10 mil tarefas semanais em Deep Agents, sendo 74% disparadas por eventos em fila.
---

*Tempo de leitura: 8 minutos. Autor: Hugo S. Nascimento.*

<!-- more -->

*Contexto: Nas auditorias de arquitetura que conduzimos na hsnlabs no Brasil, equipes de tecnologia que adotam a stack pós-1.0 frequentemente tratam LangChain, LangGraph e Deep Agents como frameworks rivais. Na prática, o debate sobre langchain vs langgraph muda completamente quando enxergamos que os três formam camadas empilhadas, cada uma trocando abstração pronta por controle determinístico sobre regras fiscais, ERPs e custo em reais.*

> **Resumo executivo para lideranças de tecnologia:** LangGraph, LangChain e Deep Agents não competem entre si. O **LangGraph** atua como o runtime durável de agentes, entregando determinismo máximo sobre transições de estado, alçadas e persistência. O **LangChain** é o framework enxuto que padroniza o loop central de ferramentas com ganchos de middleware. O **Deep Agents** entrega um harness completo com convenções prontas sobre esse mesmo loop, trazendo sistema de arquivos, subagentes, skills e memória de série. Escolher a camada errada desperdiça meses reconstruindo gestão de contexto ou introduz autonomia probabilística em fluxos financeiros que exigem precisão absoluta.

---

## 1. As três camadas da stack pós-1.0: runtime, framework e harness

Na geração pós-1.0 desse ecossistema, os três projetos open source partem da mesma premissa de engenharia: a equipe interna deve deter controle integral sobre o modelo escolhido, o contexto enviado na janela e o harness que governa a execução. Em vez de impor um único molde, a arquitetura divide responsabilidades em três camadas combináveis:

| Camada arquitetural | Papel na stack | Ponto de entrada | Modelo de contexto e controle | Melhor encaixe corporativo |
| :--- | :--- | :--- | :--- | :--- |
| **LangGraph** | Runtime de agente | `StateGraph` customizado | Controle máximo e abstração mínima; regras de negócio codificadas diretamente em nós e arestas | Fluxos regulados, integração com ERPs e pipelines que misturam código fixo com etapas de IA |
| **LangChain** | Framework de agente | `create_agent` com middleware | Loop mínimo, flexível e sem amarras prévias; engenharia define ferramentas, prompts e travas exatas | Assistentes sensíveis a latência no WhatsApp, harnesses proprietários e busca delimitada |
| **Deep Agents** | Harness de agente | `create_deep_agent` | Autonomia máxima com engenharia de contexto pronta via arquivos, subagentes, skills e memória | Dossiês comerciais B2B, preparação de contas, assistência de código e rotinas assíncronas |

Por baixo dos panos, há uma hierarquia clara de execução. O **LangGraph** é o motor de base responsável por persistência durável, streaming, recuperação de falhas e pausas para aprovação humana. Tanto a abstração `create_agent` do LangChain quanto o `create_deep_agent` do Deep Agents compilam e rodam sobre grafos do LangGraph.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/diagrams/stack-core-loop-pt.png" alt="Diagrama do loop central de agente sobre o runtime durável do LangGraph" loading="lazy">
  <figcaption class="editorial-caption">Loop central de agente sobre o runtime do LangGraph: a requisição entra no modelo, alterna entre ações em ferramentas MCP e observações e entrega o resultado auditado com checkpoints e HITL.</figcaption>
</figure>

Esse loop central é propositalmente enxuto. O modelo recebe uma solicitação, dispara uma ação nas ferramentas conectadas, lê a observação retornada e repete o ciclo até concluir a entrega. O **Deep Agents** usa exatamente esse mesmo loop, mas empacota middlewares prontos voltados para engenharia de contexto em missões longas:

* **Sistema de arquivos:** lê e grava artefatos intermediários fora da janela principal do modelo, evitando saturação de tokens.
* **Subagentes:** delega investigações especializadas em ciclos isolados sem poluir o histórico principal da conversa.
* **Skills:** carrega instruções específicas e scripts operacionais sob demanda, em vez de inflar o prompt de sistema desde o início.
* **Memória persistente:** preserva preferências, histórico de relacionamento e aprendizados entre execuções distintas.

---

## 2. Equilibrando determinismo e autonomia em produção

Toda arquitetura de agentes em produção resolve uma troca inevitável entre **autonomia** e **confiabilidade**. Quanto maior a liberdade do modelo para planejar, ramificar chamadas e encadear ferramentas, maior o potencial em tarefas abertas, porém maior também a variância de latência, risco operacional e consumo de tokens em dólar.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/diagrams/determinism-spectrum-pt.png" alt="Espectro entre determinismo e autonomia separando LangGraph, LangChain e Deep Agents" loading="lazy">
  <figcaption class="editorial-caption">Espectro entre determinismo e autonomia na prática corporativa: LangGraph entrega previsibilidade em código, LangChain equilibra o loop com middleware e Deep Agents maximiza a autonomia.</figcaption>
</figure>

Em empresas brasileiras, a decisão arquitetural correta começa mapeando onde a regra determinística é inegociável e onde o raciocínio probabilístico realmente gera margem:

1. **Determinismo estrutural no LangGraph:** quando um processo exige obediência estrita a alçadas financeiras, trilha fiscal ou regras da LGPD, codificar as transições na topologia do `StateGraph` elimina o improviso do modelo. O agente não consegue pular uma validação porque a aresta simplesmente não existe no grafo.
2. **Governança ao redor do loop com middleware no LangChain:** muitas operações funcionam bem dentro do loop padrão de ferramentas, desde que existam travas previsíveis antes e depois de cada passo. O **middleware do LangChain** injeta ganchos determinísticos para resumir histórico antes do limite de contexto, validar schemas de saída, mascarar CPF e dados pessoais sob a LGPD antes de enviar ao provedor de IA e pausar a execução para aprovação humana.
3. **Autonomia em escala no Deep Agents:** quando o caminho até a resposta não pode ser roteirizado previamente, como consolidar dossiês de contas B2B ou investigar incidentes em código, o **Deep Agents** permite que o agente gerencie seu próprio horizonte de pesquisa via subagentes e arquivos temporários.

| Vetor de governança | Grafo customizado no LangGraph | LangChain com middleware | Harness Deep Agents |
| :--- | :--- | :--- | :--- |
| **Superfície de controle** | Nós explícitos, arestas condicionais e contratos tipados de estado | Loop padrão protegido por ganchos determinísticos antes e depois de cada passo | Harness com convenções prontas gerenciando arquivos, memória, skills e subagentes |
| **Previsibilidade de custo em reais** | Alta; chamadas ao LLM ficam restritas a nós específicos e curtos | Moderada; controlada pelo limite de iterações e sumarização em middleware | Variável; subagentes em paralelo e loops longos multiplicam o gasto em reais |
| **Perfil de latência e SLA** | Previsível e baixa quando decisões de roteamento rodam em código puro | Ajustável para canais síncronos no WhatsApp com seleção enxuta de ferramentas | Orientado à profundidade em execuções assíncronas e segundo plano |
| **Conformidade e auditoria** | Garantida por máquina de estados em código e validação estrita de payload | Garantida por travas de middleware, mascaramento LGPD e pausas de aprovação | Governada por isolamento de arquivos, regras de skills e rastros no LangSmith |

---

## 3. Quando usar cada camada em operações no Brasil

A regra prática da arquitetura é direta: comece pelo **Deep Agents** quando o gargalo for pesquisa autônoma em múltiplas fontes, desça para o **LangChain** quando precisar de baixa latência síncrona ou harness sob medida e adote o **LangGraph** sempre que a lógica de negócio exigir fluxo determinístico ou escrita auditada em ERP.

### Deep Agents: dossiês comerciais B2B, CNPJ, QSA e inteligência de contas

Use `create_deep_agent` quando o principal desafio do projeto é engenharia de contexto em investigações longas. Como referência pública de escala, o agente interno de GTM da própria LangChain roda sobre `deepagents` processando cerca de 10 mil requisições por semana entre mais de 150 usuários ativos, sendo 26% iniciadas no chat e 74% disparadas de forma ambiente por eventos e agendamentos no LangSmith.

No mercado brasileiro, o encaixe mais forte aparece na preparação comercial e diligência B2B antes de reuniões executivas: subagentes isolados consultam situação cadastral de CNPJ e quadro societário QSA, cruzam histórico de negociações no CRM e consolidam transcrições e gravações de reuniões em um dossiê estruturado. Nesse desenho, basta impor teto rígido de tokens para que rotinas assíncronas em lote não inflem a fatura em dólar.

### LangChain: atendimento síncrono no WhatsApp com mascaramento LGPD

Use `create_agent` quando arquivos temporários e delegação para subagentes adicionam peso desnecessário. Canais síncronos sensíveis a latência no Brasil, como atendimento corporativo via WhatsApp Business API com SLA de poucos segundos sobre catálogo, faturas ou base normativa, exigem controle cirúrgico sobre cada token enviado no turno.

Com middleware no LangChain, o sistema aplica mascaramento determinístico de CPF, telefone e dados bancários antes da chamada ao modelo, recupera apenas trechos verificados da base e devolve a resposta sem precisar de memória pesada nem subagentes. Vale reforçar também que nem todo atendimento precisa de loop agêntico autônomo, fronteira que detalhamos em <a href="/blog/pt/post/chatbot-vs-agente/">Chatbot vs agente: quando fluxos determinísticos vencem loops autônomos</a>.

### LangGraph: conferência fiscal de NF-e, crédito B2B e alçadas no ERP

Use LangGraph quando o processo combina leitura pontual por IA com regras rígidas de negócio, ou quando a inteligência operacional reside justamente na sequência obrigatória do grafo. Em vez de confiar etapas críticas ao improviso do modelo, estruturamos fluxos financeiros e fiscais em três etapas fixas:

* **Etapa 1 · Extração estruturada:** o modelo lê apenas contrato social, balancete em PDF ou itens descritivos de NF-e e pedido de compra, sem nenhuma ferramenta de escrita ativa.
* **Etapa 2 · Validação determinística:** código Python puro consulta o CNPJ na Receita Federal, valida XML contra o pedido no TOTVS Protheus ou SAP e calcula o score de crédito pelas regras da política interna.
* **Etapa 3 · Roteamento por alçada:** arestas fixas no grafo liberam o pagamento ou pedido dentro da alçada, recusam divergências fiscais de imediato ou pausam para aprovação humana no ERP ou PIX.

Apenas a leitura documental toca o modelo probabilístico; toda a decisão financeira e contábil permanece auditável em código. Esse desenho conecta diretamente com contratos tipados de execução que detalhamos em <a href="/blog/pt/post/como-construir-ontologia-operacional-python-mcp/">Como construir uma ontologia operacional em Python e MCP</a>.

### Composabilidade entre as três camadas em produção

Escolher uma camada não bloqueia o uso das demais. Os três pacotes compõem nativamente e compartilham deploy e observabilidade unificados no **LangSmith**:

```mermaid
flowchart TD
    A["Requisição ou evento corporativo<br>Mensagem no WhatsApp, webhook de ERP ou rotina agendada"] --> B["StateGraph principal no LangGraph<br>Roteamento determinístico, travas LGPD e checkpoints duráveis"]
    B --> C["Nó create_agent no LangChain<br>Loop de baixa latência com middleware de validação"]
    B --> D["Subagente no Deep Agents<br>Arquivos, skills, memória e pesquisa multi-etapas"]
    C --> E["Observabilidade e deploy no LangSmith<br>Rastreamento ponta a ponta, avaliações e escala em produção"]
    D --> E
```

Na prática, um `StateGraph` corporativo pode usar um nó `create_agent` para triagem rápida no WhatsApp com proteção LGPD, validar saldos e alçadas em código puro sobre o ERP e delegar apenas investigações comerciais profundas para um subagente em `create_deep_agent`, mantendo rastreabilidade única no LangSmith.

| Cenário operacional no Brasil | Camada recomendada | Justificativa arquitetural |
| :--- | :--- | :--- |
| **Dossiê B2B com CNPJ, QSA, CRM e gravações de reunião** | Deep Agents | Aproveita subagentes, skills sob demanda, memória e arquivos sem código repetitivo |
| **Atendimento no WhatsApp Business API com mascaramento LGPD** | LangChain | Menor sobrecarga por turno, latência baixa e filtro determinístico de CPF via middleware |
| **Conferência de NF-e, crédito B2B, pedido de compra e alçada PIX** | LangGraph | Isola a leitura documental por IA das regras fiscais em código e aprovações no ERP |
| **Plataforma corporativa unindo compliance rígido e pesquisa aberta** | Stack composta | LangGraph governa o estado externo e gravações no ERP enquanto delega subtarefas |

---

## 4. Evolução da arquitetura e critérios práticos de migração

Entender a cronologia da stack evita decisões reativas na escolha de ferramentas:

1. **Outubro de 2022 · LangChain:** surgiu para acelerar a criação de aplicações e cadeias sobre modelos de linguagem.
2. **Janeiro de 2024 · LangGraph:** nasceu como runtime baseado em grafos para entregar execução durável, streaming e aprovações humanas nativas quando cadeias lineares não sustentavam produção.
3. **Padronização pós-1.0 · `create_agent`:** consolidou o loop padrão de modelo e ferramentas como abstração mínima e extensível por middleware sobre o motor do LangGraph.
4. **Julho de 2025 · Deep Agents:** inspirado em referências de engenharia autônoma, empacotou práticas de filesystem, subagentes e compactação diretamente sobre o loop central.

Para equipes que já operam fluxos em produção no Brasil, o critério de migração deve ser pragmático. **Permaneça no LangGraph** se a confiabilidade do negócio depende da forma explícita do grafo, das travas de LGPD e das etapas determinísticas em código. **Adote Deep Agents** em subtarefas abertas apenas quando seu grafo atual tiver virado um loop ReAct artesanal em que a engenharia perde tempo recriando sumarização e roteamento improvisado. Em qualquer camada escolhida, conecte todas as execuções à telemetria e às suítes de avaliação do **LangSmith** antes de escalar o tráfego.

---

## Referências técnicas e leituras relacionadas
- <a href="https://hsnlabs.ai/langchain/">Engenharia de produção LangChain e LangGraph da hsnlabs</a>
- <a href="/blog/pt/post/o-que-sao-agentes-de-ia-producao/">O que é agente de IA e como estruturar em produção</a>
- <a href="https://www.langchain.com/blog/deep-agents-vs-langchain-vs-langgraph">LangChain Blog: Deep Agents, LangChain, and LangGraph</a>
- <a href="https://langchain-ai.github.io/langgraph/">LangGraph Technical Documentation: runtime durável e grafos cíclicos</a>
- <a href="https://docs.langchain.com/">LangChain Documentation: agentes e middleware</a>
- <a href="/blog/pt/post/chatbot-vs-agente/">Chatbot vs agente: fronteiras arquiteturais em produção</a>
- <a href="/blog/pt/post/como-construir-ontologia-operacional-python-mcp/">Como construir uma ontologia operacional em Python e MCP</a>
- <a href="/blog/pt/post/arquitetura-agentes-braintrust-evals-cicd-langgraph/">Braintrust Evals e LangGraph: substituindo testes manuais por CI/CD determinístico</a>
