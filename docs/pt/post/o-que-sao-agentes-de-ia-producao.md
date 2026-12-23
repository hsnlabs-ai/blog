---
title: "O que é agente de IA e como estruturar em produção"
date: "2026-11-12"
updated: "2026-12-07"
category: Agentic AI
tags:
- ai-agents
- langchain
- langgraph
- deep-agents
- langsmith
- enterprise
- architecture
keywords:
- agentes de ia
- o que é agente de ia
- langgraph
- deep agents
- langsmith
description: "Entenda o que é agente de IA além de chatbots, os seis níveis de autonomia e como combinar LangGraph, Deep Agents e LangSmith em produção."
author: Hugo S. Nascimento
image: assets/images/posts/what-are-ai-agents-enterprise-production/cover.webp
tldr: A McKinsey viu 62% testando agentes, mas só 10% em escala. Agente real deixa o LLM decidir o fluxo, preso a máquinas de estado.
tldr_points:
- O Gartner prevê mais de 40% dos projetos cancelados até 2027 por custo e risco; adote o menor nível de autonomia útil.
- A LATAM cortou 15% de custo em tokens e baixou erros de rota para 1% centralizando o supervisor sobre rastros LangSmith.
---

*Tempo de leitura: 8 minutos. Autor: Hugo S. Nascimento.*

<!-- more -->

*Contexto: Lideranças de tecnologia no Brasil enfrentam uma enxurrada de fornecedores vendendo interfaces simples de chat no WhatsApp ou portais internos como se fossem agentes autônomos. Com base no guia de referência da LangChain sobre sistemas agênticos em produção e na nossa prática de arquitetura na hsnlabs, atualizamos este guia para responder de forma direta o que é agente de IA, detalhar os seis níveis de autonomia e mostrar como combinar LangGraph, Deep Agents e LangSmith sem comprometer sistemas legados nem a LGPD.*

> **Resumo executivo para lideranças de tecnologia:** Na engenharia de software, um agente de IA é um sistema que usa um grande modelo de linguagem para decidir o fluxo de controle da aplicação em tempo de execução. Diferente de chatbots ou automações rígidas, o agente escolhe os próximos passos conforme o contexto e o retorno das ferramentas. Para escapar do cemitério de pilotos, a empresa deve adotar o menor nível de autonomia suficiente, isolar regras de negócio em máquinas de estado com LangGraph, reservar Deep Agents para tarefas longas e instrumentar cada execução com observabilidade e avaliações no LangSmith.

---

## O que é agente de IA na engenharia de software?

Na prática corporativa, **o que é agente de IA** se resume a quem controla a execução do software: trata-se de um sistema que utiliza um modelo de linguagem para decidir dinamicamente qual passo, ferramenta ou rota executar a seguir, em vez de percorrer um roteiro fixo escrito em código pelo programador.

A definição da <a href="https://www.langchain.com/blog/what-is-an-agent">LangChain</a> após quatro anos em produção vai exatamente nesse ponto, complementada pela formulação da Anthropic de que agentes dirigem dinamicamente seus próprios processos e o uso de ferramentas. Para CTOs e arquitetos, o divisor de águas é objetivo: o comportamento agêntico começa quando o modelo define a próxima transição em tempo de execução, não quando apenas gera texto dentro de uma sequência engessada.

É por isso que assistentes conversacionais raramente reduzem custos operacionais. Como detalhamos na análise sobre <a href="/blog/pt/post/chatbot-vs-agente/">chatbot vs agente corporativo</a>, responder perguntas sobre PDFs não elimina trabalho manual em sistemas internos. Para substituir contratos de BPO ou destravar times presos a telas de ERP, o sistema precisa interpretar entradas não estruturadas, consultar bases reais dentro de um <a href="/blog/pt/post/o-que-e-agent-harness-producao/">agent harness governado</a> e executar transações auditáveis.

---

## Quais são os seis níveis de autonomia entre fluxos fixos e agentes de IA?

A autonomia em agentes de IA funciona como um espectro de seis níveis, e não como rótulo binário de tudo ou nada. Cada degrau define quem controla três decisões críticas da aplicação: quem gera a saída da etapa, quem escolhe o próximo passo e quem determina o conjunto de ferramentas e ações disponíveis.

Assim como a engenharia automotiva padronizou níveis numerados para parar de debater semântica comercial, classificar sistemas por grau de autonomia evita desperdício de orçamento. A matriz da LangChain separa fluxos conduzidos por código humano dos ciclos conduzidos pelo modelo em seis níveis claros:

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/diagrams/autonomy-levels-pt.png" alt="Seis níveis de autonomia em aplicações com LLM do código determinístico ao agente autônomo" loading="lazy">
  <figcaption class="editorial-caption">Seis níveis de autonomia em aplicações com LLM, detalhando quem controla a saída da etapa, a próxima transição e o espaço de ações disponíveis.</figcaption>
</figure>

| Nível de autonomia | Saída da etapa | Próxima etapa | Ações disponíveis | Uso recomendado na empresa |
| :--- | :--- | :--- | :--- | :--- |
| **1. Código determinístico** | Código | Código | Código | Cálculos fiscais, conciliação contábil exata e travas de conformidade |
| **2. Chamada única de LLM** | LLM em passo único | Código | Código | Classificação de chamados, extração de campos de notas e triagem inicial |
| **3. Cadeia sequencial** | LLM em múltiplos passos | Código | Código | Resumos estruturados, tradução técnica e enriquecimento de cadastros |
| **4. Roteador** | LLM | LLM sem ciclos | Código | Triagem de atendimento via WhatsApp direcionando para fluxos especialistas |
| **5. Máquina de estados** | LLM | LLM com ciclos | Código | Operações corporativas em LangGraph integradas a SAP, TOTVS e CRMs |
| **6. Agente autônomo** | LLM | LLM com ciclos | LLM cria ações | Pesquisa aberta ou síntese de código em que o agente constrói novas ferramentas |

O erro mais caro em projetos brasileiros acontece nos dois extremos dessa escala. Colocar um sistema de nível seis para validar pedidos de compra em ERP injeta imprevisibilidade onde bastava código determinístico. Por outro lado, tentar resolver negociações de cobrança ou exceções logísticas com cadeias rígidas de nível três faz o fluxo quebrar na primeira mensagem fora do padrão.

Na arquitetura que aplicamos na hsnlabs, a operação segura combina os dois lados: código determinístico para alçadas financeiras, regras fiscais e escrita em banco, e controle de fluxo pelo modelo apenas onde há interpretação ambígua ou decisão dinâmica de rota.

---

## Como funciona o ciclo interno de execução de agentes de IA?

Todo agente de IA opera em um ciclo contínuo de percepção, raciocínio e ação até atingir um critério de parada. A cada iteração, o modelo lê o estado persistido, escolhe uma ferramenta, observa a resposta externa, atualiza a memória da sessão e decide se executa outro passo ou encerra a tarefa.

Quatro componentes técnicos sustentam esse ciclo sem perda de contexto entre turnos:

| Componente | Papel na arquitetura | Exemplos em operação corporativa |
| :--- | :--- | :--- |
| **Modelo** | Avalia o estado atual e escolhe a próxima ação | Modelos de fronteira com raciocínio lógico e chamada estruturada de ferramentas |
| **Ferramentas** | Leem informações externas e executam ações em sistemas | APIs corporativas, réplicas de leitura, sandboxes de código, busca e servidores MCP |
| **Memória** | Preserva contexto entre turnos e tarefas longas | Histórico da sessão, bancos de estado persistentes e arquivos de políticas |
| **Ciclo de execução** | Sequencia percepção, raciocínio, ação e atualização | Padrões ReAct, planejamento explícito e grafos supervisor e executor |

```mermaid
flowchart TD
    A["1. Entrada corporativa não estruturada<br>Mensagem no WhatsApp, chamado ou evento de ERP"] --> B["2. Raciocínio do LLM e memória<br>Modelo lê o estado atual e decide o próximo passo"]
    B --> C["3. Execução delimitada de ferramentas<br>Servidores MCP, APIs, bancos e sandboxes"]
    C --> D["4. Observação e trava humana<br>Atualização de estado, aprovação LGPD e captura de rastro"]
    D --> E["5. Ciclo contínuo no LangSmith<br>Avaliações online, auditoria de trajetória e bases de teste"]
```

---

## Quando usar LangGraph, Deep Agents e LangSmith em produção?

Na arquitetura atual da LangChain após a versão 1.0, **LangGraph**, **Deep Agents** e **LangSmith** resolvem camadas complementares e não competem entre si. O LangGraph governa o grafo de execução e a persistência de estado, o Deep Agents entrega pronto o harness para missões longas com subagentes, e o LangSmith fornece traces, avaliações e melhoria contínua em produção.

Times que saltam para agentes complexos antes de entender o papel de cada camada acabam multiplicando latência e consumo em dólar por token. Na prática, a escolha da arquitetura certa depende da previsibilidade do processo e da duração da tarefa:

| Camada da arquitetura | O que resolve em produção | Quando adotar na empresa | Limite de uso |
| :--- | :--- | :--- | :--- |
| **Fluxo determinístico em código** | Regras fixas, cálculos contábeis e integrações sem ambiguidade | Processamento fiscal, conciliação exata e rotas já conhecidas | Quebra diante de entradas humanas não estruturadas |
| **LangGraph** | Orquestração como máquina de estados com checkpointer, ciclos controlados e pausa humana | Fluxos críticos em ERP, atendimento no WhatsApp e aprovações sob a LGPD | Exige modelar nós, estado tipado e transições explícitas |
| **Deep Agents** | Harness completo sobre LangGraph com planejamento em disco, compactação de contexto e subagentes isolados | Pesquisas extensas, análise de múltiplos contratos e engenharia de software autônoma | Custo maior de raciocínio para tarefas simples de turno único |
| **LangSmith** | Captura de traces em produção, suítes de evals online e offline, sandboxes e monitoramento de trajetória | Obrigatório desde o primeiro dia em qualquer agente, independente do framework | Não substitui o desenho de limites dentro do código do agente |

Se você está definindo qual camada entra em cada módulo do sistema, aprofunde os critérios arquiteturais no comparativo completo de <a href="/blog/pt/post/langchain-vs-langgraph-vs-deep-agents/">LangChain vs LangGraph vs Deep Agents em produção</a> e veja como estruturar o runtime seguro no guia de <a href="/blog/pt/post/o-que-e-agent-harness-producao/">anatomia do Agent Harness em 2026</a>.

---

## Quando realmente construir agentes de IA na empresa?

Só vale construir agentes de IA quando o processo exige interpretação dinâmica ou múltiplos desvios de rota que um fluxo determinístico não consegue prever. Em consultas simples ou extrações lineares, automações tradicionais combinadas com boa busca de dados entregam maior precisão, menor latência e fatura menor em API.

As recomendações de engenharia da LangChain convergem com os cinco critérios que aplicamos na hsnlabs antes de aprovar qualquer projeto:

1. **Comece com um único agente e instruções claras:** um modelo bem orientado com poucas ferramentas bem tipadas resolve a maioria dos fluxos sem multiplicar nós de decisão.
2. **Adicione ferramentas antes de multiplicar agentes:** quando falta capacidade operacional, exponha um novo endpoint tipado ou contrato MCP em vez de dividir o raciocínio entre vários subagentes.
3. **Adote arquitetura multiagente apenas diante de gargalos reais:** separe em roteadores ou supervisores somente quando houver excesso de ferramentas, saturação de janela de contexto ou fronteiras claras de alçada. Como mostramos no <a href="/blog/pt/post/estudo-caso-latam-airlines/">estudo de caso da LATAM Airlines em produção</a>, centralizar a resposta final em um supervisor cortou 15% de sobrecusto em tokens e latência e derrubou falhas de roteamento para 1%.
4. **Priorize recuperação estruturada de dados antes do raciocínio:** em operações guiadas por normas e catálogos, acesso exato a dados vence cadeias longas de inferência.
5. **Não automatize julgamentos sem gabarito:** se a própria equipe interna não consegue definir objetivamente o que caracteriza uma resposta correta, o agente tampouco entregará consistência.

---

## Como escalar agentes de IA com governança, LGPD e observabilidade?

Escalar agentes de IA além da prova de conceito exige instrumentar traces em produção, travar ações irreversíveis com aprovação humana sob a LGPD e rodar avaliações automatizadas antes de cada mudança no código. Sem esse ciclo fechado, qualquer ajuste de prompt corrige um caso e gera regressões silenciosas nos fluxos ligados ao faturamento.

Levantamento da McKinsey de novembro de 2025 apontou que **62 por cento** das empresas já experimentam agentes de IA, mas **não mais que 10 por cento** escalaram a tecnologia em alguma área de negócio. Na mesma direção, o Gartner projeta que **mais de 40 por cento** dos projetos de IA agêntica serão cancelados até o fim de 2027 por escalada de custos, retorno pouco claro ou ausência de controles de risco.

<figure class="article-editorial-figure">
  <img src="../../../assets/diagrams/langchain/langsmith_observ.png" alt="Painel de observabilidade em produção no LangSmith com volume de rastros, taxa de alucinação, execuções por ferramenta e notas médias" loading="lazy">
  <figcaption class="editorial-caption">Painel de observabilidade em produção no LangSmith monitorando volume de rastros, falhas de execução, taxa de alucinação online frente ao limite de alerta, chamadas por ferramenta e pontuação média de feedback.</figcaption>
</figure>

### Avaliações online, avaliações offline e auditoria de trajetória

* **Avaliações online:** monitoram amostras contínuas de traces em produção para alertar quedas de qualidade, picos de alucinação ou erros em APIs de ERP.
* **Avaliações offline:** executam testes contra bases curadas antes de cada publicação para provar com números se a nova versão melhorou ou piorou o fluxo, como detalhamos no guia de <a href="/blog/pt/post/langsmith-evals-producao-agentes/">LangSmith e evals em produção</a>.
* **Calibração de juízes baseados em LLM:** avaliadores automáticos escalam inspeções sobre milhares de interações desde que calibrados contra casos reais revisados por humanos e combinados com asserções determinísticas em código para regras financeiras.
* **Auditoria de trajetória:** em arquiteturas com LangGraph ou Deep Agents, validar apenas a resposta final oculta chamadas redundantes e desvios de rota no meio do caminho.

### Supervisão humana sob a LGPD, sandboxes e alçada de acesso

* **Aprovação humana em pontos críticos:** alçadas de crédito, estornos financeiros e alterações cadastrais sob a LGPD exigem pausa explícita do grafo para revisão humana, transformando cada correção manual em novo caso da base de testes.
* **Execução isolada em sandboxes:** qualquer script dinâmico gerado pelo agente precisa rodar em ambiente segregado, como o LangSmith Sandboxes, sem tocar o servidor principal nem credenciais de banco.
* **Controle de permissão por usuário:** implantações corporativas precisam respeitar o escopo de acesso de quem fez a solicitação, impedindo que o agente consulte registros acima da alçada permitida.

Comece pelo nível mais simples de autonomia capaz de destravar o gargalo operacional, capture traces antes do primeiro usuário externo e só amplie a independência do agente depois de mapear ontologia, limites e retorno financeiro no <a href="https://hsnlabs.ai/canvas/">The Agentic Canvas™</a> ou validar o primeiro piloto controlado no <a href="https://hsnlabs.ai/bootcamp/">Agentic Bootcamp™</a>.

---

## Referências técnicas e leituras relacionadas
- <a href="https://hsnlabs.ai/langchain/">Engenharia de produção LangChain e LangGraph da hsnlabs</a>
- <a href="https://www.langchain.com/blog/what-is-an-agent">Estudo original da LangChain: What Is an AI Agent</a>
- <a href="/blog/pt/post/langchain-vs-langgraph-vs-deep-agents/">LangChain vs LangGraph vs Deep Agents: quando usar cada um em produção</a>
- <a href="/blog/pt/post/o-que-e-agent-harness-producao/">A Anatomia do Agent Harness em 2026</a>
- <a href="/blog/pt/post/langsmith-evals-producao-agentes/">LangSmith e evals em produção: como medir agentes antes do erro</a>
- <a href="/blog/pt/post/chatbot-vs-agente/">Chatbot vs agente: por que substituir BPOs exige ontologias em produção</a>
- <a href="/blog/pt/post/estudo-caso-latam-airlines/">LATAM Airlines: agentes em produção com margem de 3%</a>
- <a href="/blog/pt/post/cemiterio-de-pocs/">Por que agentes falham: o cemitério de PoCs</a>
