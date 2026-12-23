---
title: "Always-On Agentic Architecture: 24/7 AI Agents Without Token Waste"
date: "2026-12-03"
category: Agentic AI
tags:
- always-on-agents
- event-driven
- architecture
- production
- guardrails
description: "How 24/7 AI agents operate without burning token budgets: event inbox, durable timers, persistent memory, zero-trust proxy, and outbox governance."
author: Hugo S. Nascimento
image: assets/images/posts/always-on-agents-event-driven-architecture/cover.webp
tldr: An always-on agent sleeps at zero token cost. It wakes only on queued events via an inbox lock, durable timers, and an outbox gate.
tldr_points:
- Event inbox deduplicates webhooks with a single-worker lock to stop race conditions across SAP and WhatsApp.
- Opus 5.5 cut long-horizon cost 78%, while an external proxy and outbox gate silence noise and defer HITL.
---

*Reading time: 9 minutes. Author: Hugo S. Nascimento.*

<!-- more -->

*Context: Over the past few months, proactive assistants and autonomous background agents have surged across consumer and developer products. To the end user, the system feels continuously awake, monitoring channels, following up on stalled threads, and acting without constant prompting. In enterprise production, however, keeping an LLM loop spinning 24/7 burns token budgets in hours and corrupts operational records. Drawing on Anthropic's engineering blueprint and our production deployments at hsnlabs, this post dissects the event-driven architecture that powers 24/7 agents safely without token waste.*

> **Executive Summary for Technology Leaders:** An always-on agent is not actually running all the time. "Always-on" describes the user experience, not the compute topology. Under the hood, the agent sleeps at zero token cost and wakes up only for brief, bounded runs triggered by external events. Delivering that reliability over enterprise ERPs, WhatsApp, or Slack requires five deterministic primitives around the model: an event inbox with single-worker locking, durable timers, persistent memory outside the context window, a zero-trust permission proxy, and an outbox with notification governance.

---

## Diligence Note and Primary Engineering Sources

The architectural primitives and operational trade-offs analyzed in this post draw directly from primary engineering specifications and official documentation:

* **Anthropic — Building always-on agents:** architectural reference detailing the five core primitives, run lifecycle, session management, and deferred tool calls, available at <a href="https://claude.com/resources/articles/building-always-on-agents">Building always-on agents | Claude by Anthropic</a>.
* **Anthropic — Optimizing for cost and intelligence:** empirical benchmarks on long-horizon task economics, documenting a 78% cost reduction per solved task between Opus 5 and Opus 5.5 on extended coding workloads, available at <a href="https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence">Optimizing for cost and intelligence</a>.
* **Anthropic — Components of agent memory & Compaction:** patterns for persistent state, prompt caching, and context compaction, available at <a href="https://www.anthropic.com/research/components-of-agent-memory">Components of agent memory</a> and <a href="https://platform.claude.com/docs/en/build-with-claude/compaction">Compaction Documentation</a>.
* **Anthropic — Enterprise guide to securing coding agents & Auto mode:** classifier-based risk gating and external credential proxies, available at <a href="https://claude.com/resources/articles/enterprise-guide-to-securing-coding-agents">Enterprise guide to securing coding agents</a>.
* **Model Context Protocol — MCP Apps:** interactive human-in-the-loop approval surfaces for deferred tool calls, available at <a href="https://modelcontextprotocol.io/extensions/apps/overview">MCP Apps Specification</a>.

---

## 1. The Illusion of Continuous Execution

Most enterprise chatbots are strictly reactive. A user sends a message, an API endpoint invokes the model, tools execute synchronously, and the session goes idle until the next human prompt.

Proactive agents invert this model. You ask an agent to monitor a supplier invoice, watch a pricing feed, or follow up on an unpaid receivable, and notify you only when a material state change occurs. As documented in <a href="https://claude.com/resources/articles/building-always-on-agents">Anthropic's always-on architecture guide</a>, the model still runs the exact same core reasoning loop, but the surrounding <a href="../what-is-agent-harness-production/">agent harness</a> shifts from synchronous request-response to an **asynchronous, event-driven cycle**:

1. **Sleep:** The agent consumes zero tokens and zero active compute while waiting.
2. **Wake:** An external message, webhook, or scheduled timer lands in an inbox and wakes a worker.
3. **Run:** The worker loads durable state, executes a bounded agent loop inside a session, and writes back updated progress.
4. **Return to Sleep:** Any outgoing notification is routed to an outbox, and the agent halts until the next event arrives.

<figure class="article-editorial-figure landscape">
  <img src="../../assets/diagrams/always-on-architecture-en.png" alt="Always-on agent production topology showing event inbox, single-worker lock, deterministic control boundary, durable memory, credential proxy, HITL gate, and outbox decision model" loading="lazy">
  <figcaption class="editorial-caption">Enterprise production topology for always-on agents: an asynchronous event inbox and durable timers feed a single-worker deterministic harness with externalized secrets and an outbox decision gate.</figcaption>
</figure>

Two recent shifts make this pattern viable in production. First, frontier models exhibit stronger judgment on when to act versus when to stay silent. Second, inference economics on long-horizon tasks have dropped sharply, with Anthropic reporting <a href="https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence">78% lower cost per solved task</a> on long-horizon benchmarks with Opus 5.5 compared to Opus 5, versus 40% on standard workloads.

---

## 2. Event Inbox: Eliminating Race Conditions and Lost Webhooks

When teams first build proactive agents, they often wire webhooks, cron jobs, and chat channels directly to the agent endpoint. In production, that topology fails immediately and sends pilots straight into <a href="../the-poc-graveyard/">the PoC graveyard</a>:

* **Competing Runs:** Two events arriving within milliseconds spawn parallel agent loops that overwrite each other's state.
* **Webhook Timeouts:** External providers such as WhatsApp Business API or payment gateways expect sub-second HTTP acknowledgments and treat slow LLM calls as failed deliveries.
* **Silent Event Loss:** If the worker crashes mid-run, the in-memory payload disappears permanently.

The **Event Inbox** solves this by decoupling ingestion from execution through a durable relational queue.

<figure class="article-editorial-figure landscape">
  <img src="../../assets/diagrams/always-on-inbox-en.png" alt="hsnlabs Event Inbox topology showing webhooks and channels entering an HTTP handler, persisting to a deduplicated inbox table, and serializing execution through a single worker per account" loading="lazy">
  <figcaption class="editorial-caption">Event Inbox topology: an HTTP handler persists and deduplicates incoming events before waking a single serialized worker per account.</figcaption>
</figure>

In enterprise deployments at hsnlabs, four invariants govern the inbox:

| Inbox Invariant | Engineering Mechanism | Failure Prevented |
| :--- | :--- | :--- |
| **Fast HTTP Acknowledgment** | Handler validates signature, writes row, returns `200 OK` | Prevents webhook retries and duplicate billing triggers |
| **Idempotent Deduplication** | Unique constraint on source event ID drops duplicates | Eliminates double-processing from at-least-once delivery |
| **Single-Worker Lock** | One active worker per user or account inbox at a time | Stops concurrent runs from corrupting shared memory |
| **Pending Event Batching** | Worker drains all pending rows into one combined run | Prevents fragmented replies when users send rapid bursts |

---

## 3. Timers: Follow-Ups vs. Recurring Schedules

An event inbox handles external triggers, but proactivity requires the agent to wake itself up. **Timers** provide that mechanism without keeping any process resident in memory or risking <a href="../unconstrained-agents-finite-state-machines/">unconstrained loops running unchecked overnight</a>.

<figure class="article-editorial-figure landscape">
  <img src="../../assets/diagrams/always-on-timers-en.png" alt="hsnlabs Timers topology showing an agent run writing follow-ups and schedules to a dedicated timer store polled by a background scheduler that enqueues events into the inbox" loading="lazy">
  <figcaption class="editorial-caption">Durable Timers topology: a dedicated timer table separates future deadlines from ready-to-process inbox events.</figcaption>
</figure>

Timers belong in a separate table from the inbox so the inbox holds only immediately actionable work. Production systems distinguish two timer types:

1. **Follow-ups:** One-shot deadlines created dynamically by the agent during a run, such as checking in 48 hours later if a supplier has not confirmed a purchase order. Once fired, the scheduler marks the follow-up as done.
2. **Schedules:** Recurring cadences defined by business policy or user preference, such as a daily 8:00 AM ERP reconciliation digest. When fired, the scheduler advances the due timestamp to the next occurrence and writes a fresh event to the inbox.

Because the agent manages timers via explicit tools, it can create, reschedule, or cancel follow-ups autonomously as business conditions change, while <a href="../loop-engineering-controlling-agent-costs/">loop engineering controls</a> cap retry budgets.

---

## 4. Durable Memory and Context Engineering

Because an always-on agent executes across dozens of disconnected runs, it cannot rely on ephemeral conversation history alone. Following the patterns in <a href="https://www.anthropic.com/research/components-of-agent-memory">Components of agent memory</a>, durable memory splits into four distinct layers, which in enterprise environments must live in a relational database or object store rather than local markdown files so state survives container restarts.

<figure class="article-editorial-figure landscape">
  <img src="../../assets/diagrams/always-on-memory-en.png" alt="hsnlabs Durable Memory topology showing fixed per-run baseline layers for instructions, index, and reported messages alongside on-demand retrieval for notes and task progress" loading="lazy">
  <figcaption class="editorial-caption">Durable Memory layout: core instructions, a lightweight index, and past reported messages load on every run, while detailed notes and task progress are pulled on demand.</figcaption>
</figure>

| Memory Layer | Loading Strategy | Enterprise Purpose |
| :--- | :--- | :--- |
| **User Instructions** | Loaded on every run | Enforces standing behavioral rules when no human is present to steer |
| **Notes Index** | Index loaded; details on demand | Tracks user role, preferences, and past corrections without bloating context |
| **Reported Messages** | Loaded or fetched by worker | Prevents the agent from repeating identical alerts across consecutive runs |
| **Task Progress** | Index loaded; files on demand | Allows a fresh run to resume multi-day workflows from the exact last checkpoint |

Every byte loaded at the start of a run adds to fixed context overhead. Keeping the baseline lean, pairing it with <a href="https://platform.claude.com/docs/en/build-with-claude/prompt-caching">prompt caching</a>, and running <a href="../context-engineering-enterprise-agents/">context engineering and compaction</a> when transcripts grow prevents context rot and keeps token burn predictable.

---

## 5. Permissions, Credential Proxies, and Deferred HITL

Unattended agents hold real operational authority. Connecting an always-on agent directly to SAP, TOTVS Protheus, or corporate email introduces severe security exposure if permissions live solely inside the system prompt.

As outlined in <a href="https://claude.com/resources/articles/enterprise-guide-to-securing-coding-agents">Anthropic's enterprise security guide</a> and our <a href="../how-to-build-operational-ontology-python-mcp/">operational ontology and MCP architecture</a>, production governance relies on three deterministic controls:

1. **External Credential Proxy:** API keys, OAuth tokens, and database passwords never enter the agent's runtime environment. The agent emits unauthenticated tool requests to a hardened proxy outside its sandbox, which injects credentials only after policy checks pass.
2. **Role-Based Access and Classifiers:** In multi-tenant enterprise setups, tool availability must be enforced via RBAC at the gateway layer, paired with risk classifiers that block destructive mutations automatically.
3. **Non-Blocking Deferred Tool Calls:** When an agent requires human approval for a high-stakes action, such as releasing a wire transfer or cancelling a contract, a hook defers the tool call, saves the session mid-execution, and dispatches an approval card via <a href="https://modelcontextprotocol.io/extensions/apps/overview">MCP Apps</a>. The worker is immediately freed to process other accounts. When the executive approves, the response re-enters the inbox as a new event and resumes the saved session.

---

## 6. Outbox Governance: Deciding When to Stay Silent

In synchronous chat, every turn produces a visible response. In an always-on system, most background runs should produce **no user-facing message at all**. If a price-monitoring agent checks an API every hour and nothing changed, sending an "all clear" message every 60 minutes destroys user trust.

<figure class="article-editorial-figure landscape">
  <img src="../../assets/diagrams/always-on-outbox-en.png" alt="hsnlabs Outbox Governance topology showing a completed run passing through an Outbox Gate decision model that dispatches alerts, silences and audits no-ops, or triggers deferred HITL approvals" loading="lazy">
  <figcaption class="editorial-caption">Outbox Governance topology: a dedicated decision gate routes material updates to channels, logs silent no-ops for auditing, and isolates deferred HITL approvals.</figcaption>
</figure>

There is a critical architectural trade-off in who decides whether a message reaches the user:

```mermaid
flowchart TD
    A["1. Agent Run Completes<br>Reasoning, Memory Update & Tool Execution"] --> B["2. Outbox Decision Boundary<br>Evaluate Run Trace vs. Notification Threshold"]
    B -->|Material Change| C["Dispatch to Channel<br>WhatsApp, Slack or Email via Outbox"]
    B -->|No New Signal| D["Suppress & Log<br>Mark Ignored in Outbox Audit Table"]
    B -->|High-Risk Action| E["Deferred HITL Gate<br>Pause Session & Request Executive Approval"]
```

Giving the primary agent a `send_message` tool works well with top-tier frontier models, but adds tool-selection burden on top of memory, scheduling, and domain tools. When teams run smaller or cost-optimized models in production, overloading the primary agent degrades precision.

An effective enterprise alternative is offloading notification gating to the **Outbox Dispatcher** using a dedicated lightweight decision model or deterministic rule set. The primary agent focuses strictly on domain execution and returns its findings to the worker; the dispatcher inspects the run summary against prior reported messages, dispatches genuine alerts, and logs suppressed runs with an `ignored` flag for full observability and debugging.

---

> **Validate Always-On Agents Before Scale with the Agentic Bootcamp™:** At hsnlabs, we embed senior Forward Deployed Engineers with your team to design your operational boundaries with <a href="https://hsnlabs.ai/en/canvas/">The Agentic Canvas™</a>, implement private MCP connectors, and deliver a production-validated Business Case in 1 to 5 days. <a href="https://hsnlabs.ai/en/bootcamp/">Apply for the Agentic Bootcamp™</a>.

---

## Strategic Resources and Related Reading

* <a href="https://hsnlabs.ai/en/mcp/">hsnlabs Enterprise MCP Servers Architecture</a>
* <a href="https://hsnlabs.ai/en/langchain/">hsnlabs LangChain & LangGraph Production Engineering</a>
* <a href="../what-is-agent-harness-production/">The Anatomy of an Agent Harness in 2026</a>
* <a href="../context-engineering-enterprise-agents/">Context Engineering for Enterprise AI Agents</a>
* <a href="../loop-engineering-controlling-agent-costs/">Loop Engineering: Controlling Agent Costs in Production</a>
* <a href="../unconstrained-agents-finite-state-machines/">Unconstrained Agents vs. Finite State Machines in Production</a>
