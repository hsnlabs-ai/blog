---
title: 'LATAM Airlines: Production Agents in a 3% Margin Business'
date: '2026-08-21'
category: Agentic AI
tags:
- case-studies
- latam-airlines
- production
description: Field post-mortem on deploying resilient enterprise agents in low-margin,
  high-throughput commercial aviation operations.
author: Hugo S. Nascimento
image: assets/images/posts/latam-airlines-case-study/cover.webp
tldr: On 3% margins and 31% fuel costs, LATAM cut token overhead 15% by replacing free specialist agents with one strict Supervisor node.
tldr_points:
- LangSmith logs showed 95% of 13% routing failures were real baggage needs, cut to 1%.
- Compass turns chat logs into a structured BigQuery knowledge graph beyond free text.
---

*Reading time: 4 minutes. Author: Hugo S. Nascimento.*

<!-- more -->

*Context: I analyzed LATAM Airlines public disclosures and LangSmith telemetry to understand how an enterprise operating on three percent margins deployed agents across millions of interactions without burning capital on unneeded token overhead.*

Airlines run on 3% margins. 31% of their operating cost is jet fuel. There is no slack.

If an AI agent does not create immediate value or cut costs, it dies.

I analyzed LATAM Airlines' deployment of customer experience agents in production. They process millions of interactions. They learned three hard lessons about Agentic AI at scale.

## 1. Semantic Decentralization Burns Money
LATAM initially built specialist agents for flights, hotels, and insurance. Each agent reasoned and generated final structured outputs.

Result: 15% overhead in token consumption and latency.

Fix: Strict Supervisor pattern. Specialist agents became blind tool executors. The Supervisor node handles all final semantic formatting.

**Takeaway:** Do not ask every node in your graph to reason about output structure. Centralize formatting. Cut costs by 15% without losing quality.

## 2. Telemetry Beats Prompt Hacking
In production, 13% of user interactions failed routing. The system flagged them as "out of scope."

Amateurs add prompt penalties to stop hallucinations. LATAM looked at LangSmith telemetry.

Data showed 95% of those failed queries were legitimate passenger needs such as baggage and check-in. The model didn't fail. The architecture didn't fail. The business logic was simply incomplete.

Fix: Added a dedicated Customer Care node. Routing errors dropped to 1%.

**Takeaway:** Observe production telemetry. Build production nodes for reality, not for your happy path.

## 3. The Chatbot Is Not The Product
This is my core thesis. 

A B2C chatbot is just a data collection interface. Conversations are cheap. Structured signals are valuable.

LATAM realized this. They built Compass: an internal engine that takes unstructured chat logs, applies strict semantic ontologies, and outputs a Knowledge Graph directly into BigQuery. 

When a passenger asks about "Italian restaurants near the hotel," they aren't just chatting. They are feeding a structured data pipeline with semantic preferences.

Stop building free-text wrappers. Use AI as a ruthless parser to turn noise into structured production data. 

That is how you replace legacy IT. That is how you expand margins. That is how you prove ROI to a CFO.

## Strategic Resources and Related Essays
- <a href="../how-to-build-an-enterprise-ontology-from-scratch/">How to Build an Enterprise Ontology from Scratch: Step by Step</a>
- <a href="../cleveland-clinic-case-study-operational-agents/">Case Study: How Cleveland Clinic Scaled Patient Flow with Operational Agents</a>
- <a href="../unconstrained-agents-finite-state-machines/">Case Study: 42 Calls in a Loop at 2 AM</a>
- <a href="https://hsnlabs.ai/bootcamp/">Explore the hsnlabs Agentic Bootcamp™</a>