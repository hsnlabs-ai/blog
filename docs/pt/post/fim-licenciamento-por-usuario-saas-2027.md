---
title: "O fim da cobrança por usuário no SaaS: quando a IA assume a interface em 2027"
date: "2026-11-25"
category: Future of Work
tags:
  - future-of-work
  - saas
  - economics
  - ai-agents
  - pricing
description: "A partir de 2027, agentes de IA vão operar softwares corporativos no lugar de humanos, quebrando a licença por usuário e o modelo atual de SaaS."
author: Hugo S. Nascimento
image: assets/images/posts/end-of-saas-per-seat-pricing-2027/cover.webp
canvas_banner: true
tldr: Quando agentes operam ERPs via MCP, 100 logins humanos viram 3 gerentes. A licença por usuário quebra e a alçada no CPF vira o centro.
tldr_points:
- Levantamento Growth Unhinged mostra só 5% dos investidores defendendo assento, com margens de IA em 50% a 60%.
- Contratos MCP encerram o duplo sangramento de licença e folha, exigindo assinatura no CPF sobre o assento agêntico.
---

*Tempo de leitura: 6 minutos. Autor: Hugo S. Nascimento.*

<!-- more -->

*Contexto: Auditar pilhas corporativas na hsnlabs nos últimos três anos revelou a mesma distorção em quase toda DRE. Empresas pagam licenças mensais por usuário para manter analistas clicando em telas que um agente atualiza via protocolo em milissegundos. A partir de 2027, essa conta fecha de outro jeito.*

> **Resumo executivo:** A partir de 2027, agentes conectados a bancos de dados, APIs e servidores MCP assumem a operação da maioria dos softwares feitos para telas humanas. Quando 100 operadores clicando em formulários viram 3 gerentes supervisionando fluxos agênticos, o assento deixa de ser um login humano e vira um assento agêntico cobrado por consumo ou resultado, com um CPF assinando pelas decisões.

---

## O colapso dos assentos

O SaaS cresceu sobre uma regra simples: mais funcionários geravam mais logins, e mais logins garantiam receita recorrente previsível. Todo CRM e ERP partia de olhos humanos lendo campos e mãos clicando em salvar.

Essa premissa ruiu na arquitetura. No podcast BG2, Satya Nadella evitou o bordão de que o SaaS morreu, mas previu que aplicações de negócio podem colapsar porque são bancos CRUD cuja lógica migra para agentes <a href="https://www.cxtoday.com/customer-analytics-intelligence/microsoft-ceo-ai-agents-will-transform-saas-as-we-know-it/">[2]</a>. Em teleconferência citada em maio de 2026, o CEO da Microsoft chamou assentos de mero direito a algum consumo para dar previsibilidade orçamentária <a href="https://www.growthunhinged.com/p/the-state-of-b2b-monetization-in-2026">[5]</a>.

Após a Microsoft oferecer saída voluntária a 60 mil funcionários em outubro de 2026, Nadella afirmou no DealBook Summit de novembro que todo profissional vai gerenciar agentes, citando os 11 desenvolvedores do Cowork construindo uma fábrica de software <a href="https://techcrunch.com/2026/11/18/microsoft-ceo-satya-nadella-explains-why-he-asked-60k-employees-to-quit/">[1]</a>. Cruzando isso com <a href="/blog/pt/post/o-fenomeno-high-ic/">o fenômeno High IC</a> e a <a href="/blog/pt/post/matriz-substituicao-bpo/">Matriz de Substituição de BPO</a>, cobrar por usuário perde base. Três gerentes tocando o fluxo de cem operadores não justificam cem logins.

---

## Fim do duplo sangramento

Na análise sobre <a href="/blog/pt/post/comprar-ou-construir-crm-vendas-b2b/">comprar ou construir CRM B2B</a>, chamei essa armadilha de duplo sangramento. A empresa paga duas vezes pelo mesmo processo: licenças por assento de um lado e folha de analistas que gastam 30 a 45 por cento da semana preenchendo formulários do outro.

Atalhos antigos não resolveram a raiz. Macros quebram a cada mudança visual como vimos no <a href="/blog/pt/post/colapso-rpa-legado/">colapso do RPA legado</a>, e filas manuais somem junto ao <a href="/blog/pt/post/morte-suporte-nivel-1-erp/">suporte Nível 1 de ERP</a>.

Em 2027, agentes ignoram a tela gráfica e operam via APIs tipadas e servidores MCP. Os dois sangramentos caem juntos: o humano sai da digitação e a empresa cancela licenças mantidas só para exibir formulários.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/diagrams/saas-dual-bleed-vs-agentic-seat-pt.png" alt="Diagrama comparando a pilha legada de duplo sangramento com logins humanos contra o assento agêntico supervisionado de 2027 operando via MCP e APIs tipadas" loading="lazy">
  <figcaption class="editorial-caption">Pilha legada de duplo sangramento frente ao assento agêntico supervisionado de 2027: logins visuais substituídos por protocolo sob supervisão enxuta.</figcaption>
</figure>

---

## Do clique ao protocolo

Veja um fluxo comum de faturamento ou sinistros quando a tela vira opcional. Antes, cem analistas abriam o ERP e o CRM todo dia para copiar campos e clicar em aprovações.

No desenho de 2027, um evento aciona um fluxo agêntico ligado aos dados por contratos MCP tipados. Máquinas de estado validam esquemas antes de gravar, deixando o humano para exceções e limites de risco.

```mermaid
flowchart LR
    A["100 Logins Humanos<br>Digitação Manual em Telas"] --> B{"Atalho de Protocolo<br>MCP e APIs Tipadas"}
    B -->|Rotina Validada| C["Assento Agêntico<br>Execução Sem Interface"]
    B -->|Exceção de Regra| D["3 Gerentes Humanos<br>Revisão e Limites"]
    C --> E["ERP e Razão Corporativo<br>Gravação Auditada"]
    D --> C
```

Para quem vende software, o banco e a conformidade seguem obrigatórios, mas os logins caem em uma ordem de grandeza. Cobrar por usuário humano quebra quando três gerentes tocam a vazão de cem atendentes por um assento agêntico.

---

## Economia das margens agênticas

Os dados de 2026 mostram investidores e fornecedores ajustando preços antes mesmo das renovações de 2027.

Em maio de 2026, a Growth Unhinged ouviu mais de 230 empresas B2B e mostrou que só **5%** dos investidores ainda preferem cobrança por assento e 10% preferem assinatura fixa, contra **35%** para modelo híbrido, **26%** por resultado e **24%** por uso <a href="https://www.growthunhinged.com/p/the-state-of-b2b-monetization-in-2026">[5]</a>. A adoção híbrida subiu de 25% para 37% em um ano <a href="https://www.growthunhinged.com/p/the-state-of-b2b-monetization-in-2026">[5]</a>.

Cada execução consome computação real de inferência. A Growth Unhinged aponta margem bruta mediana de IA em **50%**, abaixo dos **70% a 80%+** do SaaS clássico <a href="https://www.growthunhinged.com/p/the-state-of-b2b-monetization-in-2026">[5]</a>. A Bessemer Venture Partners registra compressão parecida entre **50% e 60%** contra **80% a 90%** do software tradicional, citando o Intercom Fin a **$0,99 por resolução concluída** <a href="https://www.bvp.com/atlas/the-ai-pricing-and-monetization-playbook">[6]</a>.

Previsões globais confirmam o ritmo. O TMT Predictions 2026 da Deloitte cita o Gartner projetando ao menos **40%** do gasto corporativo em SaaS migrando para uso, agente ou resultado até 2030 e **35%** das ferramentas pontuais absorvidas por agentes, enquanto a Maxio aponta **83%** das empresas nativas de IA já cobrando por consumo <a href="https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2026/saas-ai-agents.html">[3]</a>. Na edição 2027, a Deloitte estima até **20%** do gasto aplicativo exposto à substituição agêntica até 2030, registra **18%** dos líderes de IA cobrando por resultado e soma **41%** do M&A de SaaS ligado à IA até o terceiro trimestre de 2026 <a href="https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2027/ai-agents-in-enterprise-software.html">[4]</a>.

| Dimensão econômica | SaaS legado por usuário | Modelo híbrido por consumo | Assento agêntico supervisionado |
| :--- | :--- | :--- | :--- |
| **Unidade de cobrança** | Login humano nominal | Base fixa mais créditos | Capacidade agêntica ou entrega verificada |
| **Margem bruta** | Entre 70% e 90% | Entre 50% e 65% mista | Entre 50% e 60% ajustada |
| **Risco ao cliente** | Duplo sangramento de licença e folha | Picos de tokens em loops | Gasto atrelado ao trabalho concluído |
| **Responsabilidade** | Implícita no acesso | Diluída entre prompts | Assinatura formal de gerente |

Como destacou Julien Bek na Sequoia Capital em 2026, empresas gastam **seis dólares em serviços para cada dólar em software** <a href="https://sequoiacap.com/article/services-the-new-software/">[7]</a>. Agentes vendendo trabalho concluído disputam esse orçamento seis vezes maior.

---

## O novo assento supervisionado

Comprimir cem operadores em três gerentes elimina o desperdício de telas, mas abre duas frentes que contratos comuns de SaaS não resolvem.

A primeira é a resistência interna. Se a equipe enxerga a troca de assentos apenas como corte de vagas, trava a adoção na prática. Como discutimos em <a href="/blog/pt/post/fim-do-trabalho-estavel-transicao-fluxos-agenticos/">transição para fluxos agênticos</a>, o ganho real surge quando operadores viram donos das regras com participação nos resultados.

A segunda é a imputabilidade jurídica. Um assento agêntico concilia dez mil notas fiscais por noite, mas algoritmo não paga multa regulatória nem responde por erro de crédito. Quando cem cliques humanos viram três gerentes operando por protocolo, quem assina pelos limites desse novo assento agêntico é o gerente no próprio CPF, arquitetura detalhada em <a href="/blog/pt/post/de-usuario-a-gerente-de-agentes-assinatura-no-cpf/">de usuário a gerente de agentes com assinatura no CPF</a>.

Se você contrata tecnologia corporativa, revise as renovações de 2027 antes de travar contratos plurianuais por usuário onde seus times já podem operar via MCP. Se você constrói SaaS, pare de defender contagem de logins e precifique trabalho verificável com governança humana na raiz.

---

## Referências e bibliografia

1. <a href="https://techcrunch.com/2026/11/18/microsoft-ceo-satya-nadella-explains-why-he-asked-60k-employees-to-quit/">Microsoft CEO Satya Nadella explains why he asked 60K employees to quit</a>, Julie Bort, TechCrunch, novembro de 2026.
2. <a href="https://www.cxtoday.com/customer-analytics-intelligence/microsoft-ceo-ai-agents-will-transform-saas-as-we-know-it/">Microsoft CEO: AI Agents Will Transform SaaS as We Know It</a>, Charlie Mitchell, CX Today e BG2 Podcast, dezembro de 2024.
3. <a href="https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2026/saas-ai-agents.html">SaaS meets AI agents, TMT Predictions 2026</a>, Deloitte Insights com dados Gartner e Maxio, novembro de 2025.
4. <a href="https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2027/ai-agents-in-enterprise-software.html">AI-native software companies, TMT Predictions 2027</a>, Deloitte Insights, 2026.
5. <a href="https://www.growthunhinged.com/p/the-state-of-b2b-monetization-in-2026">The 2026 State of B2B SaaS and AI Monetization Report</a>, Kyle Poyar, Growth Unhinged, maio de 2026.
6. <a href="https://www.bvp.com/atlas/the-ai-pricing-and-monetization-playbook">The AI pricing and monetization playbook</a>, Bessemer Venture Partners, 2025 e 2026.
7. <a href="https://sequoiacap.com/article/services-the-new-software/">Services: The New Software</a>, Julien Bek, Sequoia Capital, 2026.

---

## Artigos relacionados

- <a href="/blog/pt/post/matriz-substituicao-bpo/">A Matriz de Substituição de BPO: Métricas Operacionais e Financeiras</a>
- <a href="/blog/pt/post/o-fenomeno-high-ic/">O Fenômeno High IC: Produtividade e Equipes Enxutas</a>
- <a href="/blog/pt/post/comprar-ou-construir-crm-vendas-b2b/">CRM de Vendas B2B: Comprar Salesforce, Adaptar Twenty ou Construir com Agentes</a>
- <a href="/blog/pt/post/colapso-rpa-legado/">O Mercado de RPA Está em Colapso</a>
- <a href="/blog/pt/post/morte-suporte-nivel-1-erp/">A Morte do Suporte Nível 1: Por Que Consultorias de ERP Não Sustentarão o Modelo de Horas Faturáveis</a>
- <a href="/blog/pt/post/fim-do-trabalho-estavel-transicao-fluxos-agenticos/">O fim do trabalho estável: da reação contra a IA aos fluxos agênticos</a>
- <a href="/blog/pt/post/de-usuario-a-gerente-de-agentes-assinatura-no-cpf/">De usuário a gerente de agentes: todo agente vai ter um CPF assinando por ele</a>
- <a href="https://hsnlabs.ai/bootcamp/">Conhecer o Agentic Bootcamp™ da hsnlabs</a>
