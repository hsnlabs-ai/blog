---
title: "Arquitetura Agêntica Always-On: Agentes 24h Sem Desperdício de Tokens"
date: "2026-12-03"
category: Agentic AI
tags:
- always-on-agents
- event-driven
- architecture
- production
- guardrails
description: "Como agentes de IA operam 24h sem desperdício de tokens: event inbox, timers duráveis, memória persistente, proxy zero-trust e governança de saída."
author: Hugo S. Nascimento
image: assets/images/posts/always-on-agents-event-driven-architecture/cover.webp
tldr: Agente always-on dorme com custo zero de tokens. Ele só acorda via evento em fila, trava por worker único, timer durável e outbox.
tldr_points:
- Event inbox deduplica webhooks e trava um worker por conta para proteger estado no SAP, TOTVS e WhatsApp.
- Opus 5.5 caiu 78% em tarefas longas, enquanto proxy externo e outbox filtram alertas e pausam HITL em MCP Apps.
---

*Tempo de leitura: 9 minutos. Autor: Hugo S. Nascimento.*

<!-- more -->

*Contexto: Nos últimos meses, assistentes proativos e agentes autônomos em segundo plano ganharam espaço em produtos de consumo e ferramentas de engenharia. Para o usuário final, o sistema parece continuamente desperto, monitorando canais, cobrando pendências e agindo sem comandos manuais constantes. Em produção corporativa, porém, manter um loop de LLM rodando 24 horas por dia queimaria o orçamento de tokens em poucas horas e corromperia registros operacionais. Com base na especificação técnica da Anthropic e nas implantações da hsnlabs, este post disseca a arquitetura orientada a eventos que sustenta agentes always-on operando 24h com segurança e sem desperdício de tokens.*

> **Resumo executivo para lideranças de tecnologia:** Um agente always-on não fica realmente ligado o tempo inteiro. A expressão descreve a experiência do usuário, nunca a topologia computacional. Nos bastidores, o agente permanece dormindo com custo zero de tokens e acorda apenas para execuções curtas e delimitadas disparadas por eventos externos. Entregar essa confiabilidade sobre ERPs como SAP e TOTVS Protheus, WhatsApp ou Slack exige cinco primitivas determinísticas ao redor do modelo: um event inbox com trava por worker único, timers duráveis, memória persistente fora da janela de contexto, proxy de permissões zero-trust e uma outbox com governança de notificações.

---

## Nota de Diligência e Fontes Técnicas Primárias

Os padrões arquiteturais e compromissos operacionais detalhados neste post seguem especificações oficiais de engenharia e documentação técnica primária:

* **Anthropic — Building always-on agents:** referência arquitetural detalhando as cinco primitivas centrais, ciclo de execução, sessões e chamadas adiadas de ferramentas, disponível em <a href="https://claude.com/resources/articles/building-always-on-agents">Building always-on agents | Claude by Anthropic</a>.
* **Anthropic — Optimizing for cost and intelligence:** benchmarks empíricos sobre economia em tarefas de longo horizonte, registrando redução de 78% no custo por tarefa resolvida entre o Opus 5 e o Opus 5.5 em cargas extensas de código, frente a 40% em cargas convencionais, disponível em <a href="https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence">Optimizing for cost and intelligence</a>.
* **Anthropic — Components of agent memory e Compaction:** padrões de estado persistente, cache de prompts e compactação de contexto, disponíveis em <a href="https://www.anthropic.com/research/components-of-agent-memory">Components of agent memory</a> e <a href="https://platform.claude.com/docs/en/build-with-claude/compaction">Compaction Documentation</a>.
* **Anthropic — Enterprise guide to securing coding agents e Auto mode:** barreiras de risco por classificadores e proxies externos de credenciais, disponível em <a href="https://claude.com/resources/articles/enterprise-guide-to-securing-coding-agents">Enterprise guide to securing coding agents</a>.
* **Model Context Protocol — MCP Apps:** superfícies interativas de aprovação humana para chamadas de ferramentas adiadas, disponível em <a href="https://modelcontextprotocol.io/extensions/apps/overview">MCP Apps Specification</a>.

---

## 1. A Ilusão da Execução Contínua

A maioria dos chatbots corporativos é estritamente reativa. Um usuário envia uma mensagem, um endpoint de API aciona o modelo, as ferramentas rodam de forma síncrona e a sessão aguarda ociosa até o próximo comando humano.

Agentes proativos invertem esse fluxo. Você solicita ao agente que monitore uma nota fiscal de fornecedor, acompanhe uma tabela de preços ou cobre um recebível em aberto, notificando apenas quando ocorrer uma mudança material de estado. Conforme documentado no <a href="https://claude.com/resources/articles/building-always-on-agents">guia de agentes always-on da Anthropic</a>, o modelo continua rodando o mesmo loop central de raciocínio, mas o <a href="/blog/pt/post/o-que-e-agent-harness-producao/">agent harness ao redor</a> migra do modelo síncrono para um **ciclo assíncrono orientado a eventos**:

1. **Repouso:** O agente consome zero tokens e zero computação ativa enquanto aguarda.
2. **Despertar:** Uma mensagem externa, um webhook ou um timer agendado entra na caixa de entrada e acorda um worker.
3. **Execução:** O worker carrega o estado durável, executa um loop delimitado dentro de uma sessão e grava o progresso atualizado.
4. **Retorno ao Repouso:** Qualquer notificação de saída segue para a outbox, e o agente volta a dormir até o próximo evento.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/diagrams/always-on-architecture-pt.png" alt="Topologia de produção para agentes always-on mostrando event inbox, trava por worker único, fronteira de controle determinística, memória durável, proxy de credenciais, barreira HITL e modelo de decisão na outbox" loading="lazy">
  <figcaption class="editorial-caption">Topologia corporativa de produção para agentes always-on: uma caixa de entrada assíncrona e timers duráveis alimentam um harness determinístico com trava por worker, segredos externalizados e filtro de decisão na saída.</figcaption>
</figure>

Duas mudanças recentes viabilizaram esse padrão em produção. Primeiro, modelos de fronteira demonstram maior discernimento sobre quando agir e quando permanecer em silêncio. Segundo, o custo de inferência em tarefas longas caiu de forma acentuada, com a Anthropic documentando <a href="https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence">redução de 78% no custo por tarefa resolvida</a> em benchmarks de longo horizonte com o Opus 5.5 frente ao Opus 5, contra 40% em cargas convencionais.

---

## 2. Event Inbox: Eliminando Condições de Corrida e Webhooks Perdidos

Quando equipes começam a construir agentes proativos, o impulso inicial é conectar webhooks, cron jobs e canais de mensagem diretamente ao endpoint do agente. Em produção, essa topologia colapsa rapidamente e empurra o projeto para o <a href="/blog/pt/post/cemiterio-de-pocs/">Cemitério de PoCs</a> por três razões imediatas:

* **Execuções Concorrentes:** Dois eventos chegando com milissegundos de diferença disparam loops paralelos que sobrescrevem o estado um do outro.
* **Timeouts de Webhook:** Provedores como WhatsApp Business API ou gateways de pagamento exigem confirmação HTTP em frações de segundo e tratam chamadas lentas de LLM como falha de entrega.
* **Perda Silenciosa de Eventos:** Se o worker cair no meio da execução, o payload mantido apenas em memória desaparece sem rastro.

O **Event Inbox** resolve o problema ao desacoplar ingestão e processamento por meio de uma fila relacional durável.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/diagrams/always-on-inbox-pt.png" alt="Topologia do Event Inbox da hsnlabs mostrando webhooks e canais entrando por um handler HTTP, persistindo em tabela deduplicada e serializando a execução com trava por worker único" loading="lazy">
  <figcaption class="editorial-caption">Topologia do Event Inbox: um handler HTTP persiste e deduplica eventos recebidos antes de acordar um worker serializado por conta.</figcaption>
</figure>

Nas implantações corporativas da hsnlabs, quatro invariantes governam a caixa de entrada:

| Invariante do Inbox | Mecanismo de Engenharia | Falha Evitada |
| :--- | :--- | :--- |
| **Confirmação HTTP Rápida** | Handler valida assinatura, grava linha e retorna `200 OK` | Evita retentativas de webhook e disparos duplicados de cobrança |
| **Deduplicação Idempotente** | Restrição única pelo ID de origem descarta repetições | Elimina processamento duplo em entregas at-least-once |
| **Trava por Worker Único** | Apenas um worker ativo por usuário ou conta por vez | Impede que execuções paralelas corrompam a memória compartilhada |
| **Agrupamento de Pendências** | Worker consolida todas as linhas pendentes em uma única rodada | Evita respostas fragmentadas quando o usuário envia rajadas de texto |

---

## 3. Timers: Follow-Ups vs. Agendamentos Recorrentes

O event inbox trata gatilhos externos, mas a proatividade exige que o agente acorde a si mesmo no futuro. Os **Timers** oferecem esse mecanismo sem manter nenhum processo preso em memória e sem o risco de <a href="/blog/pt/post/agentes-ilimitados-maquinas-estados-finitos/">agentes ilimitados dispararem chamadas em loop na madrugada</a>.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/diagrams/always-on-timers-pt.png" alt="Topologia de Timers da hsnlabs mostrando a execução do agente gravando prazos em tabela dedicada varrida por um agendador contínuo que insere eventos no inbox" loading="lazy">
  <figcaption class="editorial-caption">Topologia de Timers Duráveis: uma tabela dedicada separa prazos futuros dos eventos prontos para execução imediata no inbox.</figcaption>
</figure>

Timers ficam em uma tabela separada da caixa de entrada para que o inbox contenha apenas trabalho pronto para execução imediata. Sistemas em produção separam duas categorias:

1. **Follow-ups:** Prazos únicos criados dinamicamente pelo próprio agente durante uma execução, como verificar em 48 horas se um fornecedor confirmou o pedido de compra. Ao disparar, o agendador marca o follow-up como concluído.
2. **Agendamentos Recorrentes:** Cadências fixas definidas por política de negócio ou preferência do usuário, como uma conciliação diária de ERP às 8h da manhã. Ao disparar, o agendador atualiza o prazo para a próxima ocorrência e insere um novo evento no inbox.

Como o agente manipula timers por meio de ferramentas explícitas, ele consegue criar, reagendar ou cancelar acompanhamentos conforme o contexto operacional muda, enquanto travas de <a href="/blog/pt/post/loop-engineering-controle-custos-agentes/">loop engineering</a> limitam o orçamento de retentativas.

---

## 4. Memória Durável e Engenharia de Contexto

Como um agente always-on opera ao longo de dezenas de execuções desconexas, ele não pode depender apenas do histórico efêmero de chat. Seguindo os princípios de <a href="https://www.anthropic.com/research/components-of-agent-memory">Components of agent memory</a>, a memória durável divide-se em quatro camadas distintas, que em ambientes corporativos devem residir em banco de dados relacional ou object store em vez de arquivos locais em disco para sobreviver à reinicialização de contêineres.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/diagrams/always-on-memory-pt.png" alt="Topologia de Memória Durável da hsnlabs mostrando camadas fixas carregadas por rodada e leitura sob demanda para notas detalhadas e progresso de tarefas" loading="lazy">
  <figcaption class="editorial-caption">Topologia de Memória Durável: instruções, índice leve e mensagens reportadas carregam no início de cada turno, enquanto notas detalhadas e progresso entram sob demanda.</figcaption>
</figure>

| Camada de Memória | Estratégia de Carga | Função Corporativa |
| :--- | :--- | :--- |
| **Instruções do Usuário** | Carregada em toda execução | Garante cumprimento contínuo de regras quando não há humano dirigindo o turno |
| **Índice de Notas** | Índice fixo; detalhes sob demanda | Preserva cargo, preferências e correções sem inflar a janela de contexto |
| **Mensagens Reportadas** | Carregada ou buscada pelo worker | Impede que o agente repita alertas idênticos em execuções consecutivas |
| **Progresso de Tarefas** | Índice fixo; registros sob demanda | Permite que uma nova rodada retome fluxos de vários dias do ponto exato de parada |

Cada byte carregado na abertura da execução compõe o custo fixo de contexto. Manter essa base enxuta, combinar com <a href="https://platform.claude.com/docs/en/build-with-claude/prompt-caching">prompt caching</a> e aplicar técnicas de <a href="/blog/pt/post/context-engineering-engenharia-de-contexto-agentes/">engenharia de contexto e compactação</a> quando o histórico cresce evita o context rot e mantém o gasto em dólar previsível.

---

## 5. Permissões, Proxy de Credenciais e HITL Não Bloqueante

Agentes autônomos em segundo plano operam com autoridade real de sistema. Conectar um agente always-on diretamente ao SAP, ao TOTVS Protheus ou ao e-mail corporativo cria exposição severa se os limites viverem apenas no prompt de sistema.

Como detalhado no <a href="https://claude.com/resources/articles/enterprise-guide-to-securing-coding-agents">guia corporativo de segurança da Anthropic</a> e na nossa prática de <a href="/blog/pt/post/como-construir-ontologia-operacional-python-mcp/">ontologia operacional com Python e MCP</a>, a governança em produção exige três travas determinísticas:

1. **Proxy Externo de Credenciais:** Senhas, chaves de API e tokens OAuth nunca entram no ambiente de execução do agente. O agente envia chamadas sem credenciais para um proxy isolado fora da sandbox, que injeta os segredos apenas após validar a política de acesso.
2. **RBAC e Classificadores de Risco:** Em operações corporativas multiusuário, o acesso a ferramentas precisa respeitar controle de alçada no gateway, combinado a classificadores que bloqueiam ações destrutivas antes da execução.
3. **Chamadas Adiadas Sem Bloqueio:** Quando o agente precisa de aprovação humana para uma operação sensível, como liberar uma transferência financeira ou cancelar um contrato, um hook adia a chamada da ferramenta, salva o estado da sessão no meio da execução e envia um cartão de aprovação via <a href="https://modelcontextprotocol.io/extensions/apps/overview">MCP Apps</a>. O worker fica livre no mesmo instante para atender outras contas. Quando a liderança aprova, a resposta volta ao inbox como um novo evento e retoma a sessão salva.

---

## 6. Governança da Outbox: Saber Quando Ficar em Silêncio

No chat síncrono, toda interação gera uma resposta visível. Em um sistema always-on, a maior parte das execuções em segundo plano deve terminar **sem enviar nenhuma mensagem ao usuário**. Se um agente monitora uma API de preços a cada hora e nada mudou, disparar avisos vazios a cada 60 minutos destrói a confiança operacional.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/diagrams/always-on-outbox-pt.png" alt="Topologia de Governança da Outbox da hsnlabs mostrando o fim da rodada passando por um modelo de decisão que despacha alertas reais, silencia execuções sem novidade ou aciona aprovação HITL adiada" loading="lazy">
  <figcaption class="editorial-caption">Topologia da Outbox: um modelo de decisão dedicado separa alertas reais de execuções silenciosas auditadas e aprovações humanas adiadas.</figcaption>
</figure>

Aqui reside uma decisão arquitetural crítica sobre quem decide se a notificação sai para o usuário:

```mermaid
flowchart TD
    A["1. Execução do Agente Concluída<br>Raciocínio, Atualização de Memória e Ferramentas"] --> B["2. Fronteira de Decisão da Outbox<br>Avaliar Rastro da Rodada vs. Limiar de Alerta"]
    B -->|Mudança Material| C["Despachar no Canal<br>WhatsApp, Slack ou E-mail via Outbox"]
    B -->|Sem Sinal Novo| D["Silenciar e Registrar<br>Marcar como Ignorado na Tabela da Outbox"]
    B -->|Ação de Alto Risco| E["Barreira HITL Adiada<br>Pausar Sessão e Solicitar Aprovação Executiva"]
```

Entregar ao agente principal uma ferramenta `send_message` funciona bem com modelos de fronteira de ponta, mas adiciona carga de seleção de ferramenta sobre memória, agendamento e regras de negócio. Quando operações utilizam modelos menores ou otimizados para custo, sobrecarregar o agente principal reduz a precisão de decisão.

Uma alternativa robusta em produção é delegar esse filtro ao **Dispatcher da Outbox** usando um modelo dedicado de decisão ou regras determinísticas. O agente principal concentra-se estritamente na tarefa de negócio e devolve o resultado ao worker; o dispatcher compara o resumo da rodada com o histórico reportado, entrega apenas alertas legítimos e grava mensagens suprimidas com uma flag de ignorado para auditoria e depuração completa.

---

> **Valide Agentes Always-On Antes da Escala no Agentic Bootcamp™:** Na hsnlabs, alocamos engenheiros seniores junto à sua equipe para desenhar fronteiras operacionais no <a href="https://hsnlabs.ai/canvas/">The Agentic Canvas™</a>, implantar conectores MCP privados e entregar um Business Case validado em produção em 1 a 5 dias. <a href="https://hsnlabs.ai/bootcamp/">Conhecer o Agentic Bootcamp™</a>.

---

## Recursos Estratégicos e Leituras Relacionadas

* <a href="https://hsnlabs.ai/mcp/">Prática de Servidores MCP Enterprise da hsnlabs</a>
* <a href="https://hsnlabs.ai/langchain/">Engenharia de Produção LangChain e LangGraph da hsnlabs</a>
* <a href="/blog/pt/post/o-que-e-agent-harness-producao/">A Anatomia do Agent Harness em 2026</a>
* <a href="/blog/pt/post/context-engineering-engenharia-de-contexto-agentes/">Context Engineering: Engenharia de Contexto para Agentes Corporativos</a>
* <a href="/blog/pt/post/loop-engineering-controle-custos-agentes/">Loop Engineering: Como Controlar Custos de Agentes em Produção</a>
* <a href="/blog/pt/post/agentes-ilimitados-maquinas-estados-finitos/">Agentes Ilimitados vs. Máquinas de Estado Finitas em Produção</a>
