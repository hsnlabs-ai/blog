---
title: "Why Tokens Are 2% of AI Cost While Software IP Collapses"
date: "2026-11-22"
category: Why Agents Fail
tags:
- why-agents-fail
- ai-tco
- software-ip
- enterprise-ai
- ontology
description: "Token prices fell 725x, yet 94% of enterprise AI TCO sits in integration, data, and human ops as generic SaaS IP commoditizes."
author: Hugo S. Nascimento
image: assets/images/posts/why-tokens-cost-two-percent-and-software-ip-collapses/cover.webp
canvas_banner: true
tldr: Tokens are 2% of Year 1 AI TCO while coding agents wipe out CRUD SaaS moats. Defensible IP now sits in the 94% integration and ops layer.
tldr_points:
- 'Waxi Brasil puts Year 1 CRM agent TCO at R$ 115,200: 2% tokens, 4% infra, and 94% integration, data, and human ops.'
- Cursor cloned its CMS in 3 days for $260, pushing real moats into operational ontologies and deterministic ERP links.
---

*Reading time: 7 minutes. Author: Hugo S. Nascimento.*

<!-- more -->

*Context: Over my years building Eva People and deploying production agent architectures at hsnlabs, I have sat on both sides of the enterprise software table. Founders still pitch thin workflow UIs as defensible intellectual property, while Chief Financial Officers budget for AI deployments as if API token bills were the whole invoice. Both assumptions break on contact with production.*

Two opposing illusions currently distort every boardroom conversation about enterprise AI.

Software founders and public-market investors long assumed that closed-source business applications, backed by 70% to 90% gross margins, were protected by steep engineering moats. Autonomous coding agents have shattered that assumption in months.

At the exact same moment, enterprise CFOs and CIOs fell into the mirror-image trap. Watching inference costs plunge by an order of magnitude every year, they assumed putting AI agents into production would be cheap. Live production P&Ls tell the opposite story: raw model tokens are a 2% rounding error, while integration, data governance, and ongoing human supervision consume 94% of first-year total cost of ownership.

Understanding how those two forces collide reveals where enterprise software value is dying—and where durable intellectual property actually lives.

## The Collapse of Generic Software IP

For two decades, the enterprise SaaS playbook relied on a simple barrier: writing forms, dashboards, role-based permissions, and CRUD workflows took months of engineering headcount, so buying a per-seat license beat building internal tools.

Coding agents inverted that build-versus-buy equation overnight.

In early 2026, Wall Street priced in the shift during what analysts dubbed the "SaaSpocalypse" <a href="https://techcrunch.com/2026/03/01/saas-in-saas-out-heres-whats-driving-the-saaspocalypse">[10]</a>. Between January 12 and February 23, 2026, the S&P Software & Services Index shed 25% of its value <a href="https://www.deeplearning.ai/the-batch/claude-cowork-plugins-trigger-a-saas-stock-selloff-but-partnerships-lead-to-slight-rebound">[11]</a>. Four days after Anthropic open-sourced 11 Claude Cowork workflow plugins across sales, legal, finance, and compliance, a single trading session erased more than $285 billion in software market capitalization—sending LegalZoom down 20% and Thomson Reuters down 16% <a href="https://www.deeplearning.ai/the-batch/claude-cowork-plugins-trigger-a-saas-stock-selloff-but-partnerships-lead-to-slight-rebound">[11]</a>, as nearly $1 trillion evaporated across the broader sector <a href="https://techcrunch.com/2026/03/01/saas-in-saas-out-heres-whats-driving-the-saaspocalypse">[10]</a>.

This repricing is grounded in concrete engineering economics, not market panic. Consider Cursor's documented migration of `cursor.com` off a paid headless CMS <a href="https://www.leerob.com/agents">[12]</a>. Instead of paying an agency for a one-to-two-week rewrite, VP of Developer Education Lee Robinson used coding agents to move the entire site onto raw Next.js, Markdown, Git, and object storage in three days <a href="https://www.leerob.com/agents">[12]</a>. Total token spend across hundreds of agent runs came to $260—eliminating $56,848 in accumulated CMS and CDN charges while doubling build speeds <a href="https://www.leerob.com/agents">[12]</a>.

Microsoft CEO Satya Nadella stated the structural implication plainly: traditional business applications will collapse in the agent era because they are fundamentally CRUD databases wrapped in business logic <a href="https://www.bishoprockcap.com/assets/library/bill-gurley/December%202024%20Satya%20Nadella%20%20BG2%20w%20Bill%20Gurley%20&%20Brad%20Gerstner%20(transcript)">[8]</a>. Once that logic moves into multi-repository agents operating in the AI tier, agents interact across backends indiscriminately, turning legacy application wrappers—and the <a href="/blog/post/end-of-saas-per-seat-pricing-2027/">per-seat pricing model</a> built on top of them—into interchangeable commodities <a href="https://www.bishoprockcap.com/assets/library/bill-gurley/December%202024%20Satya%20Nadella%20%20BG2%20w%20Bill%20Gurley%20&%20Brad%20Gerstner%20(transcript)">[8]</a>.

Sequoia Capital partner Julien Bek frames the commercial consequence as a shift from tools to outcomes: for every dollar spent on software, six dollars are spent on services <a href="https://www.sequoiacap.com/article/services-the-new-software">[9]</a>. Copilots sell the tool; autopilots sell the completed work <a href="https://www.sequoiacap.com/article/services-the-new-software">[9]</a>. In software engineering—which already accounts for more than half of professional AI tool usage, with agents initiating more Cursor tasks than humans—the boundary between code and execution has blurred <a href="https://www.sequoiacap.com/article/services-the-new-software">[9]</a>.

### A Reality Check on "Zero-SaaS" Claims

Before any CIO declares open season on every vendor contract, one nuance matters. The viral claim that Klarna deleted Salesforce CRM and Workday and replaced its enterprise stack with pure LLM prompts does not survive inspection <a href="https://www.cxtoday.com/crm/klarna-didnt-replace-salesforce-it-replaced-them-with-alternative-saas-apps">[13]</a>.

Klarna did terminate Salesforce and Workday under an AI and stack-simplification mandate, but it replaced Workday with Deel, kept Slack, and combined alternative SaaS tools with internal engineering <a href="https://www.cxtoday.com/crm/klarna-didnt-replace-salesforce-it-replaced-them-with-alternative-saas-apps">[13]</a>. Enterprises are not replacing software with magic. They are stripping out bloated per-seat rent-seekers and reallocating capital toward leaner systems of record and AI orchestration—a discipline we break down in our <a href="/blog/post/buy-versus-build-b2b-enterprise-crm/">buy-versus-build enterprise CRM framework</a>.

Generic application code is no longer a moat. But writing the code is no longer where the real bill sits either.

## The Token Price Illusion vs. The 94% Human and Integration Tax

While software equities repriced on the back of cheap code generation, enterprise IT budgets ran headlong into the second illusion: mistaking token deflation for total deployment cost.

Token prices really are collapsing at historic speed. Andreessen Horowitz documented "LLMflation"—a consistent 10x annual drop in inference cost at equivalent capability, including a 1,000x collapse in three years for GPT-3-class performance from $60 to $0.06 per million tokens <a href="https://a16z.com/llmflation-llm-inference-cost">[7]</a>. Epoch AI's 2026 research measures an even steeper trajectory: the cost to reach a fixed intelligence threshold has fallen roughly 47% per quarter (13x per year) since 2023, and 75x per year immediately following state-of-the-art breakthroughs <a href="https://epoch.ai/publications/the-plunging-price-of-thought">[6]</a>. On the PhD-level GPQA Diamond benchmark, cost per question plunged 725-fold in under 18 months—from $0.30 with OpenAI o3 in January 2025 to $0.0004 with GPT-5.6 Luna, dropping 4x faster than DNA sequencing and 54x faster than electricity <a href="https://epoch.ai/publications/the-plunging-price-of-thought">[6]</a>.

At 10,000 conversations per month on efficient production models like Claude Haiku 4.5, raw inference runs R$ 895.60 per month—roughly nine Brazilian centavos per conversation <a href="https://www.waxi.com.br/blog/quanto-custa-implementar-ia-empresa">[2]</a>.

Yet when Waxi Brasil audited full first-year production budgets in September 2026, those cheap tokens turned out to be the smallest line item on the P&L <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.

Across a reference CRM customer-service agent handling 3,000 conversations per month in a 50-to-500-employee company, first-year total cost of ownership reaches **R$ 115,200** <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>:

- **Model (API Tokens):** R$ 2,400/year (R$ 200/month) — **2%** <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.
- **Infrastructure (hosting, vector databases, queues, logs, monitoring):** R$ 4,800/year (R$ 400/month) — **4%** <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.
- **Integration (CRM, WhatsApp, ticketing, legacy workarounds):** R$ 30,000 — **26%** <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.
- **Data Preparation (extraction, cleaning, knowledge structuring, LGPD compliance):** R$ 18,000 — **16%** <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.
- **Training and Process Redesign (operator and reviewer enablement):** R$ 12,000 — **10%** <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.
- **Ongoing Operations (human sampling review, prompt/eval tuning, model migration, support):** R$ 48,000/year (R$ 4,000/month) — **42%** <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.

Add the last four lines together. **94% of first-year enterprise AI spend (R$ 108,000 of R$ 115,200)** pays for integration, data readiness, change management, and ongoing human supervision—not foundation model tokens <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.

Every legacy system lacking a clean API adds another R$ 10,000 to R$ 40,000 to the integration bill <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>. Even across lighter and heavier workloads, the same cost structure holds:

| 12-Month Production Profile | Annual Total | Model Tokens | Infrastructure | Integration, Data, Training & Human Ops |
| --- | --- | --- | --- | --- |
| **CRM Reference Agent** (3,000 conv/mo) | **R$ 115,200** | **2.0%** (R$ 2,400) | **4.0%** (R$ 4,800) | **94.0%** (R$ 108,000: 26% integration, 16% data, 10% training, 42% human ops) |
| **Customer Support** (1,000 conv/mo, GPT-5.6 Luna) | **R$ 84,662** | **0.1%** | **4.2%** | **95.7%** |
| **SDR Qualification** (2,000 leads/mo, Claude Sonnet 5) | **R$ 135,913** | **0.8%** | **3.6%** | **95.6%** |
| **Document Analysis** (20,000 docs/mo, Claude Opus 5) | **R$ 235,821** | **11.8%** | **5.1%** | **83.1%** |

*Source: Waxi Brasil September 2026 Enterprise AI Cost Report <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a> (infrastructure shares derived from reported model-plus-infra totals of 4.3%, 4.4%, and 16.9%).*

Your choice of build path widens that gap further. For the same 3,000-conversation CRM workload over 12 months, off-the-shelf SaaS configurations run R$ 25,000 to R$ 79,000, specialized consultancies land between R$ 111,000 and R$ 223,000, and staffing an internal engineering team runs R$ 700,000 to R$ 1.07 million <a href="https://www.waxi.com.br/blog/quanto-custa-implementar-ia-empresa">[2]</a>.

<figure class="article-editorial-figure landscape"><img src="../../assets/diagrams/ai-tco-human-layer-vs-ip-moat-en.png" alt="Enterprise AI 12-month TCO breakdown showing 2% model tokens and 4% infrastructure versus 94% integration, data, training, and human supervision alongside collapsing SaaS UI IP" loading="lazy"><figcaption class="editorial-caption">Production TCO vs. IP Migration: tokens and compute account for 6% of first-year spend while 94% funds integration, data governance, and human supervision—the exact layers where durable software moats now reside.</figcaption></figure>

## Why 95% of Pilots Stall in the PoC Graveyard

Once a CFO sees the 94% operating bill, enterprise AI failure rates stop looking mysterious. Companies are not failing because models lack reasoning power. They are failing because they budget for a 2% API experiment and skip the 94% engineering and operational transformation.

S&P Global Market Intelligence's 2025 survey of more than 1,000 North American and European enterprises found that the share of companies abandoning most of their AI initiatives surged from 17% in 2024 to 42% in 2025, with the average enterprise scrapping 46% of proofs-of-concept before reaching production due to cost, data privacy, and security blockers <a href="https://www.cybersecuritydive.com/news/AI-project-fail-data-SPGlobal/742768">[3]</a>.

MIT NANDA's *State of AI in Business 2025* study—spanning 150 executive interviews, 350 employee surveys, and 300 deployments—quantified the commercial result: **95% of generative AI pilots deliver zero measurable P&L impact**, while only around 5% drive rapid revenue acceleration <a href="https://www.fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo">[4]</a>. Crucially, MIT found that external partnerships and specialized deployments succeed roughly 67% of the time, compared to around one-third for DIY internal builds—because the root bottleneck is an organizational "learning gap" and broken workflow integration, not model intelligence <a href="https://www.fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo">[4]</a>. That exact gap is why so many initiatives end up in <a href="/blog/post/the-poc-graveyard/">the PoC graveyard</a>.

Boston Consulting Group's global survey of over 1,800 executives confirms the same distribution from the top down <a href="https://www.bcg.com/publications/2025/closing-the-ai-impact-gap">[5]</a>. Only 25% of companies extract significant value from AI, and those leaders adhere to the **10-20-70 rule**: 10% of effort on algorithms, 20% on data and technology, and 70% on people, processes, and cultural change <a href="https://www.bcg.com/publications/2025/closing-the-ai-impact-gap">[5]</a>. By concentrating on an average of 3.5 prioritized workflows instead of scattering across six or more experiments, they capture 2.1x higher expected ROI <a href="https://www.bcg.com/publications/2025/closing-the-ai-impact-gap">[5]</a>.

Notice how tightly Waxi's live accounting matches BCG's fieldwork: 6% model-plus-infrastructure versus 94% integration, data, training, and human operations. The ratios converge because reality does not negotiate.

## The New Enterprise Moat: Ontology, Integration, and Supervision

Put both halves of the market shift side by side and the strategic picture locks into focus.

When coding agents drop the cost of generating CRUD interfaces to a weekend and a few hundred dollars in tokens <a href="https://www.leerob.com/agents">[12]</a>, and inference costs fall toward zero <a href="https://epoch.ai/publications/the-plunging-price-of-thought">[6]</a>, surface-level software IP evaporates. Yet deploying reliable agents inside a real enterprise still costs R$ 100,000 to R$ 200,000 in Year 1 because the hard work has migrated down the stack <a href="https://www.waxi.com.br/blog/quanto-custa-implementar-ia-empresa">[2]</a>.

```mermaid
flowchart LR
    A["Collapsing Value Layer<br/>Generic SaaS UI & CRUD Code<br/>($260 Agent Clones / Per-Seat Erosion)"] --> B["Commoditized Compute Layer<br/>Foundation Model Tokens & Infra<br/>(2% Tokens + 4% Infra = 6% TCO)"]
    B --> C["New Defensible IP & Cost Core (94% TCO)"]
    C --> D["Operational Ontology<br/>(Typed Entities, State Machines & Invariants)"]
    C --> E["Deep Legacy Integration<br/>(Deterministic ERP, CRM & Non-API Adapters)"]
    C --> F["Error Boundaries & Compliance<br/>(Schema Guards, LGPD & Audit Trails)"]
    C --> G["Continuous Human Supervision<br/>(Sampling Evals, Exception Triage & Tuning)"]
```

For both enterprise buyers and software builders, defensible intellectual property now concentrates in four concrete layers:

1. **Operational Ontology:** Models fail when asked to guess over raw SQL schemas or <a href="/blog/post/why-rag-breaks-on-erp/">naive vector RAG on financial ERPs</a>. Durable systems encode business entities, legal rules, state transitions, and write permissions into an explicit <a href="/blog/post/what-is-an-ontology-for-ai-agents/">operational ontology for AI agents</a>.
2. **Deep Legacy Integration:** Knowing how to maintain deterministic bridges into brittle ERPs, billing engines, tax gateways, and non-API systems without corrupting production state is hard-won engineering IP—and accounts for 26% of first-year TCO on its own <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.
3. **Deterministic Error Boundaries:** Production agents require schema validation, financial approval ceilings, idempotent retries, and privacy enforcement before touching live customer or ledger records.
4. **Continuous Human Supervision:** The 42% operational line item in Waxi's audit is not wasted overhead <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>. It is the telemetry loop—human reviewers sampling edge cases, updating golden evaluation sets, managing model upgrades, and signing off on exceptions—that separates production reliability from silent drift.

## What CFOs and Founders Must Do Next

If you hold a P&L or build enterprise software, act on the arithmetic rather than the hype:

- **Stop benchmarking AI budgets on token calculators.** Multiply raw model-plus-infrastructure estimates by 15x to 20x when modeling a first-year enterprise rollout, or fund the 94% integration, data, and supervision layers explicitly from day one <a href="https://www.waxi.com.br/relatorio-custos-ia">[1]</a>.
- **Cap pilot sprawl at three high-leverage workflows.** Follow BCG's 10-20-70 discipline and MIT NANDA's external-execution finding: pick deterministic, high-volume bottlenecks and ship with specialized architectures rather than diffuse internal lab projects <a href="https://www.fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo">[4]</a> <a href="https://www.bcg.com/publications/2025/closing-the-ai-impact-gap">[5]</a>.
- **Audit SaaS renewals for CRUD rent-seeking.** Separate true systems of record and regulated workflows from thin UI wrappers that internal agents or leaner stacks can consolidate cleanly <a href="https://www.leerob.com/agents">[12]</a> <a href="https://www.cxtoday.com/crm/klarna-didnt-replace-salesforce-it-replaced-them-with-alternative-saas-apps">[13]</a>.
- **Price and build around outcomes, not screens.** If you are a software founder, abandon per-seat UI defensibility; embed your IP in domain ontologies, legacy system contracts, verifiable guardrails, and accountable human-in-the-loop operations <a href="https://www.sequoiacap.com/article/services-the-new-software">[9]</a>.

Tokens are practically free. Code is practically free. Trustworthy execution inside messy enterprise reality is where all the margin—and all the cost—now lives.

## Strategic Resources and Related Essays
- <a href="/blog/post/what-is-an-ontology-for-ai-agents/">What Is an Ontology for AI Agents? The Definitive Guide</a>
- <a href="/blog/post/the-poc-graveyard/">Why Agents Fail: The PoC Graveyard</a>
- <a href="/blog/post/buy-versus-build-b2b-enterprise-crm/">Buy versus Build: B2B Enterprise CRM, Twenty, and Agentic Stacks</a>
- <a href="/blog/post/end-of-saas-per-seat-pricing-2027/">The End of Per-Seat SaaS: When Agents Take Over the Interface in 2027</a>
- <a href="/blog/post/why-rag-breaks-on-erp/">Why I Never Use Normal RAG on Financial ERPs</a>

## References

1. Daniel Silvestre / Waxi Brasil, *Quanto custa colocar agentes de IA em operação (Relatório Waxi — Edição Setembro de 2026)*, September 2026 — https://www.waxi.com.br/relatorio-custos-ia
2. Waxi Brasil, *Quanto custa implementar IA na empresa em 2026?*, 2026 — https://www.waxi.com.br/blog/quanto-custa-implementar-ia-empresa
3. Lindsey Wilkinson / Cybersecurity Dive (S&P Global Market Intelligence 2025 Survey), *AI project failure rates are on the rise: report*, March 18, 2025 — https://www.cybersecuritydive.com/news/AI-project-fail-data-SPGlobal/742768
4. Sheryl Estrada / Fortune (MIT NANDA), *MIT report: 95% of generative AI pilots at companies are failing*, August 18, 2025 — https://www.fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo
5. Boston Consulting Group, *From Potential to Profit: Closing the AI Impact Gap*, 2025 — https://www.bcg.com/publications/2025/closing-the-ai-impact-gap
6. Luke Emberson & David Roodman / Epoch AI, *The plunging price of thought*, September 23, 2026 — https://epoch.ai/publications/the-plunging-price-of-thought
7. Guido Appenzeller / Andreessen Horowitz (a16z), *Welcome to LLMflation — LLM inference cost is going down fast*, November 2024 — https://a16z.com/llmflation-llm-inference-cost
8. Satya Nadella, Bill Gurley & Brad Gerstner / BG2 Podcast, *December 2024 Satya Nadella BG2 Transcript*, December 2024 — https://www.bishoprockcap.com/assets/library/bill-gurley/December%202024%20Satya%20Nadella%20%20BG2%20w%20Bill%20Gurley%20&%20Brad%20Gerstner%20(transcript)
9. Julien Bek / Sequoia Capital, *Services: The New Software*, March 2026 — https://www.sequoiacap.com/article/services-the-new-software
10. TechCrunch, *SaaS in, SaaS out: Here's what's driving the SaaSpocalypse*, March 1, 2026 — https://techcrunch.com/2026/03/01/saas-in-saas-out-heres-whats-driving-the-saaspocalypse
11. DeepLearning.AI / The Batch, *Claude Cowork Plugins Trigger a SaaS Stock Selloff, but Partnerships Lead to Slight Rebound*, February 2026 — https://www.deeplearning.ai/the-batch/claude-cowork-plugins-trigger-a-saas-stock-selloff-but-partnerships-lead-to-slight-rebound
12. Lee Robinson / Cursor, *Coding Agents & Complexity Budgets*, December 2025 — https://www.leerob.com/agents
13. CX Today, *Klarna Didn't Replace Salesforce & Workday with AI; It Replaced Them with Alternative SaaS Apps*, 2024 — https://www.cxtoday.com/crm/klarna-didnt-replace-salesforce-it-replaced-them-with-alternative-saas-apps
