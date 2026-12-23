---
title: "Custo humano da IA, tokens a 2% e o fim da propriedade intelectual em software"
date: "2026-11-22"
category: Why Agents Fail
tags:
  - why-agents-fail
  - tco-ia
  - propriedade-intelectual
  - ontologia
  - enterprise-ai
description: "Quando tokens custam 2% do projeto e código CRUD vira commodity, 94% da conta da IA fica no fator humano e o fosso migra para a ontologia operacional."
author: Hugo S. Nascimento
image: assets/images/posts/why-tokens-cost-two-percent-and-software-ip-collapses/cover.webp
canvas_banner: true
tldr: Tokens custam 2% do projeto enquanto agentes clonam CRUD por US$ 260. O fosso do software migrou para os 94% de legado, dados e gente.
tldr_points:
- Auditoria Waxi Brasil de R$ 115.200 no ano 1 soma 2% em tokens e 94% em integração, LGPD, treino e operação humana.
- Com 95% dos pilotos sem retorno na DRE segundo o MIT, a vantagem fica na ontologia de negócio e conectores de ERP.
---

*Tempo de leitura: 7 minutos. Autor: Hugo S. Nascimento.*

<!-- more -->

*Contexto: Ao longo dos últimos anos desenhando arquiteturas na Eva People e auditando sistemas corporativos na hsnlabs, vi dois debates opostos cegarem diretorias ao mesmo tempo. De um lado, executivos acham que a inteligência artificial vai zerar qualquer orçamento de tecnologia porque o token custa frações de centavo. De outro, fornecedores de software tradicional ainda acreditam que formulários e telas fechadas protegem suas margens. A conta real em produção desmonta as duas ilusões.*

> **Resumo executivo:** Agentes de código derrubaram o valor defensável do software CRUD de prateleira e aceleraram uma forte liquidação no mercado de SaaS, mas o sonho de automatizar empresas pagando apenas centavos de API também é falso. Dados reais de produção no Brasil mostram que tokens consomem cerca de 2% do orçamento no primeiro ano, enquanto integração, dados, capacitação e supervisão humana somam 94% do custo total. Quando o código e a inferência caminham para zero, a propriedade intelectual defensável migra para a ontologia operacional do negócio, a integração com o legado e a supervisão humana contínua.

---

## O dia em que o código fechado virou commodity

Durante duas décadas, a propriedade intelectual de uma empresa de software B2B morava em três ativos simples: código proprietário difícil de reescrever, telas cheias de regras de validação e uma base de usuários acostumada à interface.

Em 2026, esse muro ruiu em semanas. Entre 12 de janeiro e 23 de fevereiro, o índice S&P Software and Services perdeu 25% de seu valor, e uma única sessão eliminou mais de US$ 285 bilhões em valor de mercado logo após a Anthropic publicar 11 plugins abertos do Claude Cowork voltados para fluxos jurídicos, financeiros e comerciais <a href="https://www.deeplearning.ai/the-batch/claude-cowork-plugins-trigger-a-saas-stock-selloff-but-partnerships-lead-to-slight-rebound">[11]</a>. O movimento ficou conhecido como SaaSpocalypse e evaporou quase um trilhão de dólares em ações de tecnologia porque agentes autônomos de código inverteram a conta corporativa de comprar ou construir <a href="https://techcrunch.com/2026/03/01/saas-in-saas-out-heres-whats-driving-the-saaspocalypse">[10]</a>.

Não foi apenas pânico de bolsa. Em dezembro de 2025, Lee Robinson documentou como a Cursor substituiu o Sanity CMS pago do site oficial cursor.com por código próprio, arquivos Markdown e versionamento em Git <a href="https://www.leerob.com/agents">[12]</a>. A migração, antes orçada em duas semanas de trabalho com uma agência externa, foi concluída em três dias gastando apenas US$ 260 em tokens, cortou uma fatura de US$ 56.848 anuais em tráfego de rede e dobrou a velocidade de publicação <a href="https://www.leerob.com/agents">[12]</a>.

Esse diagnóstico já circulava antes mesmo da queda das ações. Em dezembro de 2024, no podcast BG2, Satya Nadella, CEO da Microsoft, afirmou que as aplicações de negócio tradicionais tendem a colapsar porque são, em essência, bancos de dados CRUD acoplados a regras de negócio que migram diretamente para a camada de agentes <a href="https://www.bishoprockcap.com/assets/library/bill-gurley/December%202024%20Satya%20Nadella%20%20BG2%20w%20Bill%20Gurley%20&%20Brad%20Gerstner%20%28transcript%29">[8]</a>. Na mesma direção, Julien Bek publicou pela Sequoia Capital em março de 2026 a análise *Services: The New Software*, defendendo que autopilotos vendem trabalho executado em vez de ferramentas de produtividade e disputam orçamentos de serviços seis vezes maiores que o mercado clássico de software <a href="https://www.sequoiacap.com/article/services-the-new-software">[9]</a>. Como analisamos em <a href="/blog/pt/post/comprar-ou-construir-crm-vendas-b2b/">comprar ou construir CRM de vendas B2B</a> e em <a href="/blog/pt/post/fim-licenciamento-por-usuario-saas-2027/">o fim da cobrança por usuário no SaaS</a>, o código de interface deixou de ser barreira de entrada.

---

## A falácia do token a centavos e a nuance da Klarna

Quem olha só para essa metade da história erra a conta. Como o preço da inferência despenca em ritmo exponencial, diretores financeiros passam a tratar projetos de agentes como despesa irrelevante de computação.

A deflação de modelos é real e bem medida. A Andreessen Horowitz batizou o fenômeno de LLMflation ao registrar uma queda anual de dez vezes no custo de inferência, com a capacidade equivalente ao GPT-3 recuando mil vezes em três anos, de US$ 60 para US$ 0,06 por milhão de tokens <a href="https://a16z.com/llmflation-llm-inference-cost">[7]</a>. Em setembro de 2026, a Epoch AI confirmou que o preço para atingir o mesmo desempenho cai cerca de 47% por trimestre desde 2023 e que o custo por questão no exame científico GPQA Diamond despencou 725 vezes em menos de 18 meses, de US$ 0,30 no modelo o3 para US$ 0,0004 no GPT-5.6 Luna <a href="https://epoch.ai/publications/the-plunging-price-of-thought">[6]</a>.

Mesmo assim, a ideia de que uma empresa grande substitui toda a sua pilha de software por prompts gratuitos é falsa. O exemplo da Klarna virou folclore de LinkedIn como prova de morte instantânea de todo aplicativo corporativo, mas uma apuração da CX Today mostrou o quadro completo: embora a fintech tenha encerrado contratos com Salesforce e Workday combinando consolidação interna e inteligência artificial, ela trocou a Workday pela plataforma Deel, manteve o Slack operando e compôs novos aplicativos enxutos ao lado de ferramentas internas <a href="https://www.cxtoday.com/crm/klarna-didnt-replace-salesforce-it-replaced-them-with-alternative-saas-apps">[13]</a>.

O software fechado barato de copiar perdeu margem, mas a complexidade operacional da empresa não desapareceu. Ela apenas mudou de linha no orçamento.

---

## O orçamento real de 2026: 2% em tokens contra 94% no fator humano

Quando abrimos o Custo Total de Propriedade, a ideia de IA a preço de banana não fecha na contabilidade real no Brasil.

O relatório de setembro de 2026 da Waxi Brasil abriu a composição financeira completa de um agente de atendimento integrado ao CRM operando 3.000 conversas por mês <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>. A conta do primeiro ano soma R$ 115.200, mas a distribuição desse dinheiro surpreende quem só lê tabelas de preços de APIs:

* Tokens de modelo de IA: apenas 2% do orçamento, equivalentes a R$ 2.400 ao ano <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.
* Infraestrutura e hospedagem: apenas 4% da conta, ou R$ 4.800 ao ano <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.
* Integração com sistemas e fluxos: 26% do investimento total <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.
* Tratamento de dados e adequação à LGPD: 16% do orçamento <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.
* Capacitação das equipes e adoção: 10% dos recursos <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.
* Operação humana contínua e supervisão: 42% de todo o gasto do primeiro ano <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.

Somando integração, dados, capacitação e operação humana contínua, 94% do custo total não têm relação com o preço do token. Nos cenários mais leves mapeados pela Waxi, a fatia do modelo encolhe ainda mais, caindo para 0,1% em um agente de atendimento com 1.000 conversas mensais e para 0,8% em fluxos de pré-vendas SDR <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.

Os dados do guia de implementação da mesma consultoria confirmam que o gargalo está na operação e na integração, não na nuvem <a href="https://www.waxi.com.br/blog/quanto-custa-implementar-ia-empresa">[2]</a>. No mercado brasileiro em 2026, um diagnóstico sério custa entre R$ 10 mil e R$ 40 mil, o primeiro caso de uso integrado exige entre R$ 30 mil e R$ 120 mil e a operação assistida demanda de R$ 5 mil a R$ 20 mil mensais <a href="https://www.waxi.com.br/blog/quanto-custa-implementar-ia-empresa">[2]</a>. Ao comparar rotas de execução para o mesmo volume de 3.000 conversas por mês, o custo anual vai de R$ 25 mil a R$ 79 mil em ferramentas prontas, de R$ 111 mil a R$ 223 mil com consultoria especializada e salta para a faixa de R$ 700 mil a R$ 1,07 milhão quando a empresa monta uma equipe interna dedicada <a href="https://www.waxi.com.br/blog/quanto-custa-implementar-ia-empresa">[2]</a>.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/diagrams/ai-tco-human-layer-vs-ip-moat-pt.png" alt="Diagrama comparando a estrutura de custos de um agente corporativo onde tokens consomem 2% e a camada humana e de integração consome 94%, deslocando a propriedade intelectual para a ontologia operacional" loading="lazy">
  <figcaption class="editorial-caption">Decomposição do custo real em produção: quando tokens caem a 2% e código CRUD vira commodity, os 94% humanos definem onde reside a propriedade intelectual defensável.</figcaption>
</figure>

A tabela abaixo resume essa inversão econômica usando o orçamento de referência da Waxi Brasil e cruza cada linha com o nível de proteção competitiva que ela entrega à empresa <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.

| Camada do projeto | Participação no primeiro ano | Referência no caso base de R$ 115.200 | Poder como fosso competitivo |
| :--- | :--- | :--- | :--- |
| Tokens e modelos de IA | 2% no CRM, 0,1% no atendimento leve, 0,8% em SDR | R$ 2.400 ao ano | Nulo, sofre deflação trimestral severa |
| Infraestrutura de nuvem | 4% do orçamento total | R$ 4.800 ao ano | Baixo, facilmente replicado por rivais |
| Integração ao legado | 26% do projeto | Conectores de CRM, ERP e regras vivas | Alto, exige domínio dos fluxos reais |
| Dados e conformidade LGPD | 16% do projeto | Limpeza de base, trilhas e permissões | Alto, transforma lixo relacional em ontologia |
| Capacitação de equipes | 10% do projeto | Treinamento e redesenho da rotina | Médio para alto, destrava uso recorrente |
| Operação humana contínua | 42% do projeto | Curadoria, revisão de exceções e auditoria | Crítico, sustenta qualidade na produção |

---

## Por que 95% dos pilotos não chegam na DRE

Essa proporção de 94% contra 2% explica por que tantos projetos morrem no <a href="/blog/pt/post/cemiterio-de-pocs/">Cemitério de PoCs</a>.

Empresas aprovam protótipos medindo apenas a assinatura de um modelo de linguagem e ignoram o custo de engenharia de dados, segurança e operação contínua. Quando a conta real aparece na segunda-feira, o projeto trava. Um levantamento da S&P Global Market Intelligence com mais de mil empresas da América do Norte e da Europa mostrou que a fatia de companhias abandonando a maioria de suas iniciativas de IA saltou de 17% em 2024 para 42% em 2025, com 46% das provas de conceito descartadas antes de entrar em produção por conta de custos imprevistos, privacidade de dados e riscos de segurança <a href="https://www.cybersecuritydive.com/news/AI-project-fail-data-SPGlobal/742768">[3]</a>.

O estudo *The GenAI Divide*, conduzido pela iniciativa MIT NANDA após analisar 300 implantações públicas e entrevistar 150 executivos e 350 profissionais, chegou ao número mais duro do mercado: 95% dos pilotos corporativos de IA generativa não geram impacto mensurável no resultado financeiro da DRE <a href="https://www.fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo">[4]</a>. A causa raiz não é a inteligência do modelo, e sim a falha de integração aos fluxos reais de trabalho, tanto que projetos conduzidos por parcerias especializadas alcançam cerca de 67% de taxa de sucesso, contra um terço disso nas construções internas isoladas <a href="https://www.fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo">[4]</a>.

Os dados globais do Boston Consulting Group reforçam o mesmo ponto. A pesquisa AI Radar com mais de 1.800 executivos mostrou que apenas um quarto das organizações extrai valor real de suas iniciativas <a href="https://www.bcg.com/publications/2025/closing-the-ai-impact-gap">[5]</a>. O grupo que captura retorno 2,1 vezes maior que a concorrência segue a regra 10-20-70: aloca 10% do esforço em algoritmos, 20% em dados e tecnologia e 70% em pessoas, processos e transformação cultural, concentrando apostas em uma média enxuta de 3,5 casos de uso prioritários <a href="https://www.bcg.com/publications/2025/closing-the-ai-impact-gap">[5]</a>.

---

## Onde mora a nova propriedade intelectual defensável

Juntando esses dois lados, a estratégia para quem compra ou constrói software fica direta.

Se um agente de código clona uma tela SaaS em três dias por US$ 260 <a href="https://www.leerob.com/agents">[12]</a> e o custo da inferência cai pela metade a cada trimestre <a href="https://epoch.ai/publications/the-plunging-price-of-thought">[6]</a>, esconder lógica simples atrás de licenças por usuário não protege nenhuma empresa. Ao mesmo tempo, o fato de o token custar 2% do projeto não torna a implantação barata nem automática <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>. Pelo contrário, o dinheiro e o fosso competitivo migraram exatamente para a camada de 94% que um concorrente não consegue copiar com um prompt de fim de semana.

Na prática de engenharia na hsnlabs, essa proteção competitiva se apoia em três frentes:

1. **Ontologia operacional do negócio:** mapear entidades reais, invariantes contábeis, exceções fiscais, regras de alçada e significados semânticos da operação em contratos explícitos, como detalhamos em <a href="/blog/pt/post/o-que-e-uma-ontologia-para-agentes-ia/">o que é uma ontologia para agentes de IA</a>. Sem ontologia, modelos chutam chaves estrangeiras e corrompem dados de clientes.
2. **Integração profunda no legado:** acoplar agentes por meio de APIs tipadas, servidores MCP e máquinas de estado determinísticas a sistemas transacionais antigos como ERPs e CRMs, superando as limitações apontadas em <a href="/blog/pt/post/por-que-rag-falha-em-erp/">por que RAG tradicional falha em ERPs financeiros</a> e atendendo às exigências de auditoria e LGPD.
3. **Supervisão humana contínua:** manter operadores treinados no papel de gerentes de agentes, responsáveis por revisar exceções de risco, calibrar avaliações de qualidade e sustentar os 42% de operação assistida que seguram a qualidade na DRE.

```mermaid
flowchart LR
    A["Código CRUD e Inferência<br>Tendência a Commodity"] --> B["Tokens a 2% e Infra a 4%<br>Barreira Técnica Zerada"]
    C["Ontologia Operacional<br>Regras e Semântica do Negócio"] --> D["94% do Custo Real<br>Integração, LGPD e Supervisão"]
    E["Legado ERP e CRM<br>Dados Sujos e Exceções"] --> D
    D --> F["Fosso Competitivo Defensável<br>Execução Auditada na DRE"]
    B -.-> F
```

Para quem lidera uma empresa tradicional, a lição de orçamento é direta: pare de negociar projetos de IA olhando para o centavo do token e exija escopo fechado para os 94% de integração, saneamento de dados e operação assistida antes de assinar qualquer prova de conceito. Para quem constrói produtos de software, aceite que formulários e APIs genéricas perderam valor e construa sua defesa na ontologia viva do cliente, onde as regras reais da operação transformam modelos baratos em entrega auditável.

---

## Referências

1. <a href="https://www.waxi.com.br/relatorio-custos-ia">Quanto custa colocar agentes de IA em operação: Relatório Waxi, Edição Setembro de 2026</a>, Daniel Silvestre, Waxi Brasil, setembro de 2026.
2. <a href="https://www.waxi.com.br/blog/quanto-custa-implementar-ia-empresa">Quanto custa implementar IA na empresa em 2026?</a>, Waxi Brasil, novembro de 2026.
3. <a href="https://www.cybersecuritydive.com/news/AI-project-fail-data-SPGlobal/742768">AI project failure rates are on the rise: report, S&P Global Market Intelligence 2025 Survey</a>, Lindsey Wilkinson, Cybersecurity Dive, março de 2025.
4. <a href="https://www.fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo">MIT report: 95% of generative AI pilots at companies are failing, MIT NANDA The GenAI Divide</a>, Sheryl Estrada, Fortune, agosto de 2025.
5. <a href="https://www.bcg.com/publications/2025/closing-the-ai-impact-gap">From Potential to Profit: Closing the AI Impact Gap, BCG 10-20-70 Rule</a>, Boston Consulting Group, 2025.
6. <a href="https://epoch.ai/publications/the-plunging-price-of-thought">The plunging price of thought</a>, Luke Emberson e David Roodman, Epoch AI, setembro de 2026.
7. <a href="https://a16z.com/llmflation-llm-inference-cost">Welcome to LLMflation: LLM inference cost is going down fast</a>, Guido Appenzeller, Andreessen Horowitz, novembro de 2024.
8. <a href="https://www.bishoprockcap.com/assets/library/bill-gurley/December%202024%20Satya%20Nadella%20%20BG2%20w%20Bill%20Gurley%20&%20Brad%20Gerstner%20%28transcript%29">Satya Nadella on Business Applications & CRUD Databases, BG2 Podcast Transcript</a>, Bill Gurley e Brad Gerstner, dezembro de 2024.
9. <a href="https://www.sequoiacap.com/article/services-the-new-software">Services: The New Software</a>, Julien Bek, Sequoia Capital, março de 2026.
10. <a href="https://techcrunch.com/2026/03/01/saas-in-saas-out-heres-whats-driving-the-saaspocalypse">SaaS in, SaaS out: Here's what's driving the SaaSpocalypse</a>, TechCrunch, março de 2026.
11. <a href="https://www.deeplearning.ai/the-batch/claude-cowork-plugins-trigger-a-saas-stock-selloff-but-partnerships-lead-to-slight-rebound">Claude Cowork Plugins Trigger a SaaS Stock Selloff, but Partnerships Lead to Slight Rebound</a>, DeepLearning.AI The Batch, fevereiro de 2026.
12. <a href="https://www.leerob.com/agents">Coding Agents & Complexity Budgets: Cursor Replacing Headless CMS in 3 Days</a>, Lee Robinson, dezembro de 2025.
13. <a href="https://www.cxtoday.com/crm/klarna-didnt-replace-salesforce-it-replaced-them-with-alternative-saas-apps">Klarna Didn't Replace Salesforce & Workday with AI; It Replaced Them with Alternative SaaS Apps</a>, CX Today, 2024.

---

## Artigos relacionados

- <a href="/blog/pt/post/o-que-e-uma-ontologia-para-agentes-ia/">O Que É uma Ontologia para Agentes de IA? O Guia Definitivo</a>
- <a href="/blog/pt/post/cemiterio-de-pocs/">Por Que Agentes Falham: O Cemitério de PoCs</a>
- <a href="/blog/pt/post/comprar-ou-construir-crm-vendas-b2b/">CRM de Vendas B2B: Comprar Salesforce, Adaptar Twenty ou Construir com Agentes</a>
- <a href="/blog/pt/post/fim-licenciamento-por-usuario-saas-2027/">O fim da cobrança por usuário no SaaS: quando a IA assume a interface em 2027</a>
- <a href="/blog/pt/post/por-que-rag-falha-em-erp/">Por Que RAG Tradicional Falha em ERPs Financeiros</a>
