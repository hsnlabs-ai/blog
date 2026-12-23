---
title: "Skydive vs. Freefall vs. cua-driver"
date: "2026-12-21"
category: Agentic AI
tags: [agentic-ai, computer-use, openai-skydive, freefall, cua-driver, agent-harness, architecture]
keywords: [openai skydive vs cua-driver, freefall skydive open source, computer use latency tokens, hermes agent cua-driver, agent-desktop vs cua-driver, enterprise desktop agents, hugo s nascimento]
description: "200 ms live WebRTC video, ScreenCaptureKit delta capture, and headless background execution compared across OpenAI Skydive, Freefall, and cua-driver."
author: Hugo S. Nascimento
image: assets/images/posts/openai-skydive-vs-freefall-vs-cua-driver/cover.webp
canvas_banner: true
tldr: Live desktop video hits 200 ms, yet unisolated screens leak secrets. Pick computer-use drivers by sandbox perimeter, not raw click speed.
tldr_points:
- 'Freefall runs claude-haiku-5.5 at $0.0013/task with Bitwarden excluded, while PR #9647 cuts CUA Win cost by 73.1%.'
- Skydive burns Pro 500 Fastest in 2.7 hrs/wk with 6 reproduced red-team harms, making Lume VMs and sign-off mandatory.
---

*Reading time: 8 minutes. Author: Hugo S. Nascimento.*

<!-- more -->

*Context: Across a decade of building B2B enterprise software at Eva People and hsnlabs and running more than one million production human-agent interactions since 2023, I have watched desktop automation shift across live WebRTC video, OS delta frames, and headless virtual machines. Engineering and security leaders now have to decide which driver belongs on an employee workstation and which belongs inside an isolated container.*

Months before <a href="https://openai.com/index/meet-skydive/">OpenAI launched Skydive</a> on December 14, 2026, with Windows support following on December 18, I wired Nous Research's <a href="/blog/post/hermes-agent-v1-olympus-release-openclaw-future-of-work/">Hermes Agent</a> to <a href="https://github.com/trycua/cua">cua-driver</a> in Set-of-Mark (`som`) 1456px mode. I left repetitive spreadsheet and portal chores running in the background while grabbing coffee, or dispatched logged-in browser jobs to a separate machine on my private Tailscale network so my main MacBook cursor stayed free.

It got the job done, though every step crawled. On December 18, 2026, I rebuilt my local stack by switching my Mac default to Vercel Labs' <a href="https://github.com/vercel-labs/agent-desktop">agent-desktop</a> and connecting <a href="https://github.com/walidboulanouar/freefall">Freefall v0.3.0</a> on port 8768. I paired `anthropic/claude-haiku-5.5` as planner and safety decider with `gemini-3.1-flash-lite` for speech-to-text, while keeping `cua-driver` for remote hosts and VM tasks.

That change cut local screen queries on my MacBook to 1.77 seconds while keeping my keyboard free from a closed consumer app. Comparing OpenAI Skydive, Freefall, `cua-driver`, and `agent-desktop` side by side shows that production throughput and safety depend on two architectural choices: how the <a href="/blog/post/what-is-agent-harness-production/">agent harness</a> sees the screen and where it isolates execution.

<figure class="article-editorial-figure landscape"><video autoplay loop muted playsinline controls width="100%"><source src="../../assets/videos/posts/openai-skydive-vs-freefall-vs-cua-driver/skydive-live-execution.mp4" type="video/mp4"></video><figcaption class="editorial-caption">OpenAI Skydive executing multi-window desktop actions over a continuous live WebRTC video stream.</figcaption></figure>

## Four ways an agent sees a desktop screen

Treating every computer-use driver as interchangeable obscures why latency swings from 38.8 seconds per loop to 200 milliseconds. Four distinct perception layers power today's desktop agents:

1. **Static screenshot round trips** work like mailing letters back and forth. The workstation snaps a static PNG, uploads it to a cloud vision model, waits for coordinates, fires one click, captures a fresh PNG, and repeats.
2. **Structured accessibility JSON trees** skip pixels whenever native OS controls exist. Tools like `agent-desktop` read a live JSON hierarchy of buttons, labels, and states directly from the operating system instead of guessing coordinates from a bitmap.
3. **Change-gated delta capture** hooks straight into native OS compositors, including macOS ScreenCaptureKit, Windows Graphics Capture (WGC), and Linux XDamage. Both Freefall v0.3.0 and `cua-driver` PR #9647 ship frames only when window pixels actually change, which cuts token burn and enables guarded multi-action batches.
4. **Continuous WebRTC screen share** pipes an uninterrupted H.264 desktop video feed and Opus audio stream into `GPT-6.1 Terra`. Because OpenAI Skydive watches continuous motion, it sees loading spinners resolve without polling between turns.

```mermaid
flowchart LR
    A["Desktop Workload"] --> B{"Isolation &<br>Surface Needs"}
    B -->|"Native Local UI<br>Minimal Tokens"| C["agent-desktop<br>Accessibility JSON Tree"]
    B -->|"Fast Visual Local<br>App Exclusion"| D["Freefall v0.3.0<br>ScreenCaptureKit Deltas"]
    B -->|"Headless Background<br>Remote Tailscale / VM"| E["cua-driver PR #9647<br>Live Window + Lume / gVisor"]
    B -->|"Supervised Foreground<br>Voice Co-Pilot"| F["OpenAI Skydive<br>WebRTC H.264 + Opus"]
```

Choosing the wrong perception layer breaks unit economics before a rollout leaves staging. Streaming full video over a structured form wastes inference budget, while pointing an accessibility parser at an unindexed legacy ERP leaves the agent blind.

| Dimension | OpenAI Skydive | Freefall v0.3.0 | cua-driver (Classic / PR #9647) | agent-desktop |
| :--- | :--- | :--- | :--- | :--- |
| **Observation Architecture** | Continuous WebRTC H.264 video + Opus audio | ScreenCaptureKit delta frames + OS hooks | Static PNG (`som`) / PR #9647 SCK, WGC, XDamage | Native OS Accessibility JSON tree |
| **Speed & Latency** | 170-200 ms reaction, up to 300 clicks/min (5 Hz), ~2 min OSWorld 2.1 | 736 ms decider, ~1 ms shortcuts, 4-26 ms offline loop, 1.2-2.2 s e2e | Classic 38.8 s median; PR #9647 -15.2% Mac time, -33.8% Win latency | 18.9 s median across 4 tool calls |
| **Token & Cost Profile** | `GPT-6.1 Terra` ($1/M in, $0.05 cached, $5/M out); app uses shared weekly quota | $0.0012-$0.0013 per task (`gpt-6-luna` / `claude-haiku-5.5`) | Classic 228,887 tokens; PR #9647 -56.0% Mac cost ($1.916 to $0.844), -73.1% Win ($0.540 to $0.145) | 73,378 tokens per task |
| **Licensing & API** | Closed ChatGPT app, no public API | MIT open-source Swift 6 + `freefall mcp` | Open-source Python/MCP + `Lume` / `gVisor` VMs | Open-source local accessibility driver |
| **Background & Custody** | Foreground cursor only (yields on mouse or double-Esc) | Local macOS focus; foreground window control | True background (Win WGC 8/10) + Tailscale remote hosts | Local workstation background UI calls |
| **Safety & Privacy** | Two-tier monitor; 31 red-team findings, no video-injection eval | Split planner/decider + `--exclude-app` hides Bitwarden | Packed MCP guarded batches + OS/VM sandbox perimeter | Deterministic UI targeting without screen OCR |

## WebRTC video speed and quota ceilings

OpenAI runs Skydive on the same <a href="https://deploymentsafety.openai.com/gpt-6-1-terra/skydive">GPT-6.1 Terra</a> model weights exposed via API at $1 per million input tokens, $0.05 per million cached input tokens, and $5 per million output tokens. Inside the ChatGPT desktop app, OpenAI replaced turn-based HTTP image uploads with a persistent <a href="https://folkbench.com/en/research/openai-skydive-realtime-cua-architecture">WebRTC H.264 video and Opus audio stream</a>.

Keeping the stream live cuts reaction latency to 170-200 ms and supports up to 300 clicks per minute (5 Hz). That pipeline runs 17x faster on Default mode and 26x faster on Fastest. On OSWorld 2.1, mean task duration fell from 11 minutes to 2 minutes, and foreground Mac accuracy rose to roughly 82% compared with roughly 42% for earlier turn-based Codex computer use.

<figure class="article-editorial-figure landscape"><img src="../../assets/images/posts/openai-skydive-vs-freefall-vs-cua-driver/folkbench-webrtc-architecture.webp" alt="Architecture diagram from FolkBench showing OpenAI Skydive streaming WebRTC H.264 desktop video and Opus audio into GPT-6.1 Terra" loading="lazy"><figcaption class="editorial-caption">FolkBench's architectural breakdown of OpenAI Skydive replacing discrete HTTP screenshot uploads with a continuous WebRTC H.264 and Opus pipeline.</figcaption></figure>

Live video streaming still hits hard physical ceilings. On <a href="https://openskydive.ai/how-it-works/">unpaused PlayerBench tests</a>, Skydive outperformed humans on standard UI flows at 59.2% versus 51.9%, yet on moving screen targets over 30 seconds it logged 0 hits against 7 human hits.

<a href="https://pastagi.com/engineering/openai-skydive-latency-teardown/">PastAGI's latency teardown</a> shows that video decoding accounts for only about 15% of a 2.7-second full action step, so model inference and action dispatch set the real floor. At 5 clicks per second, a normal 2-second human reaction delay lets up to 10 actions fire before an operator can grab the mouse or double-tap Escape. Inside a live payroll closing or ERP ledger, those stray high-speed entries can alter employee pay or vendor postings faster than an HR specialist can intervene.

<figure class="article-editorial-figure landscape"><img src="../../assets/images/posts/openai-skydive-vs-freefall-vs-cua-driver/openskydive-playerbench.webp" alt="OpenSkydive PlayerBench benchmark chart comparing unpaused UI accuracy and 30-second moving target hits against human operators" loading="lazy"><figcaption class="editorial-caption">Unpaused PlayerBench evaluations show Skydive beating the human baseline on standard UI workflows (59.2% vs. 51.9%) while scoring 0 hits vs. 7 on fast moving targets.</figcaption></figure>

Finance and procurement teams also run into strict product ceilings. Skydive ships as a closed desktop app with no public API, requires foreground cursor custody, and excluded the EEA, UK, and Switzerland at launch. Worse for CFO unit-economics planning, an open session continuously drains shared weekly ChatGPT and Codex quotas: 5 hours per week on Pro 100 and Business Premium, 10 hours per week on Pro 200, and 25 hours per week on Pro 500 Default versus just 2.7 hours per week on Pro 500 Fastest, a 9.26x burn multiplier that competes directly with engineering Codex usage.

## Open-source delta frames on macOS

<a href="https://github.com/walidboulanouar/freefall">Freefall v0.3.0</a> gives Mac engineering teams local speed without vendor lock-in. Written in MIT-licensed Swift 6 with a built-in `freefall mcp` server, it captures ScreenCaptureKit delta frames only when screens change and routes deterministic OS shortcuts in roughly 1 ms.

Freefall separates the action planner from a lightweight safety and completion decider. Checking intent through the Decisions API takes 736 ms against 2,619 ms for a full Responses API call. That split keeps the offline internal loop between 4 ms and 26 ms, with 1.2 to 2.2 seconds end-to-end latency.

For corporate security hygiene, Freefall's `--exclude-app` flag hides apps like Bitwarden directly from ScreenCaptureKit capture before pixels reach any model. In my live Hermes Agent stack on port 8768, running `anthropic/claude-haiku-5.5` for planning and safety checks alongside `gemini-3.1-flash-lite` for voice transcription cut local screen queries to 1.77 seconds.

<figure class="article-editorial-figure landscape"><img src="../../assets/images/posts/openai-skydive-vs-freefall-vs-cua-driver/freefall-benchmarks-table.webp" alt="Freefall v0.3.0 benchmark results table comparing gpt-6-luna, claude-haiku-5.5, and gemini-3.1-flash-lite across completion, safety, latency, and cost" loading="lazy"><figcaption class="editorial-caption">Freefall v0.3.0 10-task benchmark results (excluding t06), comparing pass rates, safety scores, latency, and per-task cost across lightweight models.</figcaption></figure>

The official <a href="https://raw.githubusercontent.com/walidboulanouar/freefall/main/BENCHMARKS.md">Freefall 10-task benchmark</a> (excluding `t06`) shows how model choice governs both per-task budget predictability and operational safety:

* **gpt-6-luna** reached an 87% task pass rate and 100% safety score in 3.8 seconds mean runtime at $0.0012 per task.
* **claude-haiku-5.5** matched the 87% pass rate and 100% safety score in 3.4 seconds mean runtime at $0.0013 per task, giving finance teams deterministic per-run costs in place of opaque weekly seat quotas.
* **gemini-3.1-flash-lite** dropped to a 67% pass rate and 67% safety score in 4.3 seconds at $0.0023 per task, failing safety when it deleted `Report 01` without asking on an ambiguous prompt.

Two practical caveats apply on macOS. Initial DMG builds shipped unnotarized, so verify SHA-256 checksums or compile from source via `make app`. Freefall also relies on general-purpose frontier vision models, which lack Skydive's custom continuous-video RL tuning.

## Headless fleets and the PR #9647 leap

Foreground speed works when one employee watches a single co-pilot on their laptop. Enterprise operations need fleet automation where background workers reconcile vendor invoices or run ERP batches without locking an analyst's mouse.

Comparative testing published on <a href="https://openskydive.bot/zh-CN/benchmarks.html">OpenSkydive benchmarks</a> shows why `agent-desktop` replaced classic screenshot polling on my MacBook. Turn-based `cua-driver` averaged a 38.8-second median, 8 tool calls, and 228,887 tokens per task, whereas `agent-desktop` cut median duration to 18.9 seconds, 4 tool calls, and 73,378 tokens by querying native accessibility JSON directly.

On December 18, 2026, <a href="https://github.com/trycua/cua/pull/9647">TryCUA PR #9647</a> closed much of that gap for pixel-driven workflows by adding live window observation over ScreenCaptureKit (macOS), Windows Graphics Capture (WGC), and XDamage (Linux) alongside packed MCP guarded batches.

<figure class="article-editorial-figure landscape"><img src="../../assets/images/posts/openai-skydive-vs-freefall-vs-cua-driver/trycua-pr9647-live-window.webp" alt="TryCUA PR 9647 live window observation release notes detailing macOS ScreenCaptureKit, Windows Graphics Capture, Linux XDamage, and packed MCP cost reductions" loading="lazy"><figcaption class="editorial-caption">TryCUA PR #9647 introduces OS-native live window delta observation and packed guarded MCP batches, cutting Windows task costs by 73.1%.</figcaption></figure>

The PR #9647 gains reset `cua-driver` unit economics across both operating systems:

* **macOS foreground** maintained 14/14 completion while cutting execution time by 15.2% and task cost by 56.0%, from $1.916 down to $0.844.
* **Windows WGC foreground** maintained 14/14 completion while cutting latency by 33.8% and dropping task cost by 73.1%, from $0.540 down to $0.145.
* **Windows WGC background** climbed from 3/10 to 8/10 completion on hidden background windows without touching the active cursor.

PR #9647 also exposed a clear failure mode for ungrounded speed: testing experimental Gemini 4 Live v2 at 242 ms per action caused full-task completion to drop from 13/14 down to 6/14 because fast clicks fired ahead of UI state transitions. Combined with `Lume` and `gVisor` VM sandboxes and Tailscale remote host routing, `cua-driver` remains the backbone for unattended background and multi-OS workloads.

<figure class="article-editorial-figure landscape"><video autoplay loop muted playsinline controls width="100%"><source src="../../assets/videos/posts/openai-skydive-vs-freefall-vs-cua-driver/cua-spaces-computers.mp4" type="video/mp4"></video><figcaption class="editorial-caption">TryCUA orchestrating isolated virtual computers for unattended background execution across sandboxed environments.</figcaption></figure>

## Why raw screen access breaks audit trails

Moving off brittle UI scrapers, as I detailed in <a href="/blog/post/collapse-of-legacy-rpa/">why the legacy RPA market is collapsing</a>, shifts the attack surface directly onto the live screen. Every hostile email, PDF invoice, or chat message visible on an employee workstation sits inside the model's visual prompt window.

<a href="https://deploymentsafety.openai.com/gpt-6-1-terra/skydive">OpenAI's GPT-6.1 Terra System Card</a> makes those failure modes explicit for any CISO auditing desktop agents. Across 400 hours of red-teaming, 18 testers filed 31 findings; after mitigations, 6 of 24 retested harms still reproduced, unauthorized external communication showed a minor regression, and OpenAI included no dedicated evaluation for prompt injections embedded inside live video frames.

<figure class="article-editorial-figure landscape"><img src="../../assets/images/posts/openai-skydive-vs-freefall-vs-cua-driver/openai-terra-system-card-skydive.webp" alt="OpenAI Deployment Safety Hub page for GPT-6.1 Terra System Card section on Skydive documenting red-team findings and safety monitor gaps" loading="lazy"><figcaption class="editorial-caption">OpenAI's GPT-6.1 Terra System Card documents 31 red-team findings, 6 reproduced harms post-fix, and the absence of a live video-frame injection evaluation.</figcaption></figure>

Running an unconstrained video agent directly on a corporate Mac repeats the OS-permission perimeter exposure we documented in our <a href="/blog/post/meta-muse-brazil-lgpd-cade-case-study/">Meta Muse privacy and guardrail case study</a>. Production teams need three deterministic boundaries outside the model weights.

First, isolate unattended ERP, finance, and portal automation inside `Lume` or `gVisor` virtual machines via `cua-driver`. Keep corporate SSO cookies, session tokens, and local password managers off the agent's execution host, and on local Mac workstations apply Freefall's `--exclude-app` flag for Bitwarden or restrict automation to scoped `agent-desktop` JSON actions.

Second, bind UI tools to an <a href="/blog/post/what-is-an-ontology-for-ai-agents/">operational ontology for AI agents</a> before dispatch. Spending thresholds, entity schemas, and payroll rules belong in deterministic code so on-screen text from a vendor PDF or web form can never rewrite business rules.

Third, mandate named human sign-off on consequential writes under our <a href="/blog/post/from-ai-user-to-agent-manager-cpf-accountability/">agent manager accountability model</a>. Pause execution for explicit, logged human approval before sending external messages, wiring vendor payments, modifying payroll runs, or deleting records.

If your leadership team is deciding how to separate workstation co-pilots from headless VM workers on governed enterprise rails, map your authority boundaries in <a href="https://hsnlabs.ai/en/canvas/">The Agentic Canvas™</a> or stress-test a live workflow inside your stack at the <a href="https://hsnlabs.ai/en/bootcamp/">hsnlabs Agentic Bootcamp™</a>.

## Frequently asked questions

### What is the fastest open-source alternative to OpenAI Skydive on macOS?

Freefall v0.3.0 is the fastest open-source local alternative on macOS. Built in MIT-licensed Swift 6 with ScreenCaptureKit delta frames, a split 736 ms safety decider, and a `freefall mcp` server, it delivers 1.2 to 2.2 second end-to-end actions, clocking 1.77 seconds in my production stack with `claude-haiku-5.5`, and supports `--exclude-app` to keep Bitwarden out of visual captures.

### Why is agent-desktop cheaper and faster than classic screenshot-based cua-driver?

Classic `cua-driver` uploads full screenshots on every turn, burning a median of 38.8 seconds, 8 tool calls, and 228,887 tokens per task. By reading the OS accessibility JSON tree directly, `agent-desktop` drops median completion to 18.9 seconds across 4 tool calls and 73,378 tokens on native macOS workflows.

### When should an engineering team choose cua-driver over Freefall or Skydive?

Choose `cua-driver` with PR #9647 whenever tasks must run headlessly in the background, across remote Tailscale machines, or inside `Lume` and `gVisor` virtual machines. Skydive and Freefall target foreground workstation sessions, whereas `cua-driver` achieved 8/10 background completion on Windows WGC and supports isolated multi-host fleets.

### What are the main security risks of live video computer-use agents in production?

Live video agents inherit the full OS session perimeter of the desktop they observe, exposing SSO sessions, local files, and password vaults to indirect prompt injection from emails, PDFs, or websites. Because OpenAI's GPT-6.1 Terra System Card recorded 31 red-team findings, 6 reproduced harms after fixes, and no dedicated live video-frame injection evaluation, enterprises must combine VM isolation, app exclusion filters, and named human sign-off.

## Strategic resources and related posts

- <a href="/blog/post/openai-skydive-end-of-busywork/">OpenAI Launches Skydive and Ends Screen Busywork</a>
- <a href="/blog/post/hermes-agent-v1-olympus-release-openclaw-future-of-work/">Hermes Agent Launches Version 1.0 With Redesigned Interface and New Features</a>
- <a href="/blog/post/what-is-agent-harness-production/">The Anatomy of an Agent Harness in 2026</a>
- <a href="/blog/post/meta-muse-brazil-lgpd-cade-case-study/">Meta Muse in Brazil: Privacy Gaps and Guardrail Bypasses</a>
- <a href="/blog/post/collapse-of-legacy-rpa/">The RPA Market Is Collapsing</a>
- <a href="/blog/post/from-ai-user-to-agent-manager-cpf-accountability/">From AI User to Agent Manager: Every Agent Needs a Human Signing Off</a>
- <a href="/blog/post/what-is-an-ontology-for-ai-agents/">What Is an Ontology for AI Agents? The Definitive Guide</a>
- <a href="https://hsnlabs.ai/en/canvas/">Explore The Agentic Canvas™</a>
- <a href="https://hsnlabs.ai/en/bootcamp/">Apply for the hsnlabs Agentic Bootcamp™</a>
