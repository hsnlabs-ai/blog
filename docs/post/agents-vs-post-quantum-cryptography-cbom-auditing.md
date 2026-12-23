---
title: "Agents vs. Post-Quantum Cryptography: Auditing Legacy Codebases with CBOM"
date: "2026-12-02"
category: Agentic AI
tags:
  - agentic-ai
  - post-quantum-cryptography
  - cbom
  - code-auditing
  - enterprise-ai
description: "How engineering teams deploy read-only discovery agents, OWASP CycloneDX CBOM, and HITL gates to audit legacy codebases for post-quantum migration."
author: Hugo S. Nascimento
image: assets/images/posts/agents-vs-post-quantum-cryptography-cbom-auditing/cover.webp
canvas_banner: true
tldr: Post-quantum migration stalls on repo blindness, not math. Read-only agents map CycloneDX CBOMs while engineers gate every key change.
tldr_points:
- NIST IR 8547 deprecates RSA and ECDSA after 2030, while EO 14412 sets 2030 to 2031 deadlines for critical systems.
- Event-driven read-only MCP agents generate ECMA-424 CBOMs for deterministic triage and strict HITL pull-request gates.
---

*Reading time: 6 minutes. Author: Hugo S. Nascimento.*

<!-- more -->

*Context: Over my years building enterprise software systems at Eva People and architecting agentic pipelines at hsnlabs, I have watched multi-year infrastructure migrations stall not because teams lacked new algorithms, but because nobody knew what was actually running across legacy repositories. The December 2026 cryptographic alerts turn post-quantum migration from a theoretical security memo into an immediate software inventory and agent engineering problem.*

In early December 2026, nine fierce market rivals—Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, and Oracle—published an unprecedented joint statement urging organizations to accelerate their transition to post-quantum cryptography (PQC) as fast as possible <a href="https://www.anthropic.com/news/joint-statement-post-quantum-cryptography">[2]</a>.

That joint industry call followed coordinated disclosures from the White House Office of the National Cyber Director (ONCD), the National Security Agency (NSA), and CISA confirming that frontier AI models had solved previously open mathematical problems with real implications for cryptographic systems <a href="https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities">[3]</a>. Separately, Anthropic disclosed that unreleased Claude models had uncovered a theoretical lattice-math shortcut touching assumptions behind modern PQC schemes—a finding external cryptographers judged computationally impractical today, but sharp enough to trigger immediate government briefings <a href="https://www.cnbc.com/2026/12/03/tech-microsoft-anthropic-quantum-crypto-nsa-warning.html">[6]</a>.

While federal agencies emphasized that current AI advances pose no immediate, widespread break of deployed encryption <a href="https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities">[3]</a>, Cloudflare CEO Matthew Prince captured the shift in a blunt warning on X: *"Do not ignore this. Do not underestimate it."* Calling the coming era "post-AI" cryptography, Prince added that researchers acted responsibly and engineering teams still have time, *"but this is no longer a drill"* <a href="https://startups.com.br/ciberseguranca/em-acao-conjunta-big-techs-fazem-apelo-por-criptografia">[1]</a><a href="https://www.cnbc.com/2026/12/03/tech-microsoft-anthropic-quantum-crypto-nsa-warning.html">[6]</a>.

For CTOs, VPs of Engineering, and enterprise architects, the operational takeaway has nothing to do with hiring advisory firms to write slide decks about quantum physics. The bottleneck is an engineering discovery problem: mapping every legacy cryptographic primitive hidden across hundreds of repositories before binding regulatory clocks run out.

## The Regulatory Clock Now Has Hard Dates

For a decade, post-quantum cryptography lived in academic working groups. By late 2026, it became a set of fixed deprecation dates and federal procurement mandates.

On October 27, 2026, the National Institute of Standards and Technology (NIST) finalized **NIST IR 8547**, formally deprecating quantum-vulnerable public-key algorithms—RSA, ECDSA, EdDSA, finite-field Diffie-Hellman (DH/MQV), and elliptic-curve Diffie-Hellman (ECDH/MQV)—after 2030 and disallowing them entirely after 2035 <a href="https://csrc.nist.gov/pubs/ir/8547/final">[8]</a>. Those legacy primitives are replaced by NIST's finalized standards—**FIPS 203 (ML-KEM)** for key establishment, **FIPS 204 (ML-DSA)** and **FIPS 205 (SLH-DSA)** for digital signatures, alongside HQC as a backup key-encapsulation mechanism <a href="https://csrc.nist.gov/pubs/ir/8547/final">[8]</a>.

At the federal compliance level, White House **Executive Order 14412**, signed in June 2026, sets even tighter milestones for High Value Assets (HVAs) and high-impact systems: December 31, 2030 for post-quantum key establishment, December 31, 2031 for post-quantum digital signatures, and end-of-2030 compliance for federal contractors <a href="https://blog.cloudflare.com/post-quantum-eo-2026">[7]</a>. Leading infrastructure providers are moving faster still: Cloudflare pulled its own full PQC readiness target forward to 2029 and already protects more than two-thirds of its browser traffic with PQC encryption <a href="https://blog.cloudflare.com/post-quantum-eo-2026">[7]</a>.

Meanwhile, the NSA's December 2026 press release and six-step technical advisory (**PP-26-4956**) highlight the immediate operational risk of *Harvest Now, Decrypt Later* (HNDL): adversaries are already capturing encrypted traffic today to decrypt it once capable quantum or mathematical breakthroughs arrive <a href="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation">[4]</a><a href="https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF">[5]</a>. For long-lived data, firmware signatures, and hardware roots of trust, waiting until 2030 is mathematically equivalent to being exposed today.

## Why Migration Stalls on Cryptographic Blindness

If the standards are finalized and the deadlines are public, why do large enterprises stall on execution?

Because the real bottleneck is not lattice arithmetic. It is cryptographic blindness.

A mid-to-large technology organization running several hundred microservices, legacy monoliths, and third-party vendor integrations rarely knows where its cryptography actually lives. Inside real production environments, engineers routinely uncover:

- Hardcoded RSA-2048 keys buried in decade-old payment or ERP integration modules.
- Legacy JWT signing libraries pinned inside containerized services whose maintainers left the company years ago.
- Internal mutual TLS (mTLS) certificates and custom X.509 certificate authorities spanning Kubernetes clusters and private VPCs.
- Third-party SDK dependencies, SSH bastion configurations, and firmware signing pipelines that break silently if cipher suites change.

Attempting to catalog this sprawl with quarterly spreadsheets and developer questionnaires fails before migration starts. Spreadsheets go stale the afternoon someone merges a new package lockfile, and manual grep scripts miss indirect dependencies, infrastructure-as-code templates, and runtime certificate bindings.

This is precisely the kind of high-volume, cross-repository engineering toil that specialized **discovery and auditing AI agents** are built to eliminate. At hsnlabs, we treat PQC readiness strictly as a software architecture and automated inventory problem—not a consulting engagement—built on read-only agentic discovery, structured ontologies, and deterministic execution gates.

## The Agentic Discovery Blueprint: From Raw Repos to CycloneDX CBOM

An enterprise PQC audit agent must never start by rewriting source code. Its first job is to eliminate cryptographic blindness by producing a continuous, machine-readable inventory.

<figure class="article-editorial-figure landscape">
  <img src="../../assets/diagrams/pqc-cbom-auditor-agent-pipeline-en.png" alt="Architecture of a read-only agentic discovery pipeline emitting an OWASP CycloneDX CBOM and routing NIST IR 8547 risk tiers to a human-in-the-loop approval gate" loading="lazy">
  <figcaption class="editorial-caption">Read-only discovery agents map cryptographic debt into a deterministic CycloneDX CBOM before engineers authorize any key or TLS mutation.</figcaption>
</figure>

The industry standard for that inventory is the **OWASP CycloneDX Cryptography Bill of Materials (CBOM)**, originally created by IBM Research and standardized in CycloneDX v1.6+ (**ECMA-424**) <a href="https://cyclonedx.org/capabilities/cbom">[9]</a>. Just as a Software Bill of Materials catalogs package versions, a CBOM records every cryptographic asset—algorithms, key sizes, padding modes, X.509 certificates, TLS protocols, and dependency chains—in a machine-readable graph <a href="https://cyclonedx.org/capabilities/cbom">[9]</a>.

To build this reliably in production without burning tokens or risking code corruption, engineering teams structure the discovery pipeline around three core patterns:

1. **Strict Read-Only Perimeter Isolation:** Discovery agents operate inside <a href="/blog/post/perimeter-isolation-mcp-data-contracts/">isolated read-only MCP data contracts</a> with zero write credentials to Git branches, secret managers, or cloud key vaults. They inspect ASTs, lockfiles, Terraform and Helm manifests, API gateway definitions, and certificate stores solely to extract cryptographic metadata.
2. **Event-Driven Continuous Scanning:** Rather than paying an LLM to re-read entire monorepos on a cron loop, teams trigger lightweight parsers via <a href="/blog/post/always-on-agents-event-driven-architecture/">event-driven agentic pipelines</a> whenever a commit modifies dependency manifests, TLS ingress rules, or authentication middleware.
3. **Enterprise Cryptographic Ontology:** Raw CBOM files only become actionable when linked to business context. By anchoring CBOM records inside an <a href="/blog/post/how-to-build-an-enterprise-ontology-from-scratch/">enterprise operational ontology</a>, engineering teams connect an obscure OpenSSL call in `service-billing-v2` to its data classification, external partner SLA, and regulatory exposure under EO 14412.

## Deterministic Risk Triage and Strict HITL Approval Gates

Once the discovery agent emits a validated CycloneDX CBOM, the worst mistake an engineering team can make is asking an LLM to "rank the biggest quantum risks" via free-form prompting. Probabilistic scoring does not belong in compliance or cryptography engineering.

Instead, the pipeline routes the structured CBOM through a deterministic <a href="/blog/post/what-is-agent-harness-production/">production agent harness</a> that separates reasoning from policy enforcement:

```mermaid
flowchart LR
    A["Read-Only Repo Discovery<br/>Code, IaC, Certs & APIs"] --> B["CycloneDX CBOM<br/>ECMA-424 Inventory"]
    B --> C["Deterministic NIST Risk Classification<br/>HNDL & IR 8547 Deadlines"]
    C --> D["HITL Engineer Approval Gate<br/>Scoped PR & Hybrid TLS Rollout"]
```

In the classification stage, deterministic rule engines—not language models—evaluate every CBOM component against fixed criteria derived from NIST IR 8547 and NSA PP-26-4956:

- **HNDL Exposure Horizon:** Does the encrypted payload carry sensitive customer, financial, or national-security data whose confidentiality lifespan extends past 2030?
- **Network Blast Radius:** Is the primitive exposed on a public TLS 1.3 ingress endpoint or restricted to ephemeral internal RPCs?
- **Patchability Friction:** Is the key embedded in rotatable cloud load balancers, or baked into signed firmware and hardware roots of trust that NSA warns are hardest to update post-deployment <a href="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation">[4]</a>?

Only after deterministic triage assigns remediation priority does a coding agent draft a scoped pull request—for example, upgrading an ingress gateway to **TLS 1.3 with IETF RFC 10024 post-quantum/traditional hybrid key exchange** <a href="https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF">[5]</a> or swapping a deprecated signing library.

Even then, **strict Human-in-the-Loop (HITL) approval gates** remain non-negotiable. Autonomous agents must never self-merge changes that rotate cryptographic keys, alter X.509 root CAs, modify TLS handshakes, or touch B2B partner mTLS certificates. A single unreviewed PR that breaks backward compatibility on a partner webhook or invalidates a hardware signature chain can halt revenue or brick field devices instantly. Every cryptographic mutation requires a <a href="/blog/post/from-ai-user-to-agent-manager-cpf-accountability/">named human engineer signing off</a> on integration test telemetry before deployment.

## Standards, Deadlines, and the Agent-Human Split

To keep engineering, architecture, and risk committees aligned, teams should map every PQC directive explicitly to what discovery agents automate versus what human engineers own.

| Standard / Directive | Binding Requirement & Deadline | Discovery & Triage Agent Role | Human Engineering & Governance Role |
| :--- | :--- | :--- | :--- |
| **NIST FIPS 203, 204 & 205** <a href="https://csrc.nist.gov/pubs/ir/8547/final">[8]</a> | Standardized PQC algorithms: ML-KEM (key establishment), ML-DSA & SLH-DSA (digital signatures), with HQC as KEM backup. | Scans codebases and vendor SDKs to verify library support for FIPS 203/204/205 primitives and flags legacy dependencies. | Selects target parameter sets, benchmarks latency/payload impact on APIs, and approves dependency upgrades. |
| **NIST IR 8547** <a href="https://csrc.nist.gov/pubs/ir/8547/final">[8]</a> | Finalized Oct 27, 2026: deprecates RSA, ECDSA, EdDSA, DH, and ECDH after 2030; disallows all quantum-vulnerable public-key crypto after 2035. | Cross-references every discovered algorithm and key size against the 2030 deprecation and 2035 disallowance tables deterministically. | Owns architecture refactoring schedules for legacy monoliths and signs off on exception waivers for isolated systems. |
| **Executive Order 14412** <a href="https://blog.cloudflare.com/post-quantum-eo-2026">[7]</a> | Federal High Value Assets must adopt PQC key establishment by Dec 31, 2030 and digital signatures by Dec 31, 2031; federal contractors by end-2030. | Maps cryptographic assets to system criticality tiers in the enterprise ontology and tracks contractor-facing interface compliance. | Certifies HVA boundary scopes, aligns multi-year capital budgets, and submits formal compliance attestations. |
| **NSA PP-26-4956 & CNSA 2.0** <a href="https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF">[5]</a> | 6-step guide: inventory crypto, adopt TLS 1.3 + RFC 10024 hybrid key exchange, stand up PQC CAs, re-sign code/firmware, detect weak live crypto (ML-KEM-1024 / ML-DSA-87). | Automates step 1 (continuous codebase/IaC inventory) and drafts PRs for step 2 (TLS 1.3 hybrid profiles) and step 6 (telemetry alerts). | Stands up PQC Certificate Authorities, manages HSM/root-of-trust ceremonies, and authorizes B2B partner certificate rotations. |
| **OWASP CycloneDX CBOM (ECMA-424)** <a href="https://cyclonedx.org/capabilities/cbom">[9]</a> | Open, machine-readable standard cataloging algorithms, keys, certs, protocols, and CycloneDX Attestations (CDXA) as compliance-as-code. | Generates and updates versioned CBOM artifacts on every repository or infrastructure change with zero manual spreadsheet entry. | Audits CBOM schema completeness across non-Git vendor appliances and integrates CDXA artifacts into release gates. |

## Start With Visibility, Not Panic

The joint December 2026 warning from nine major technology providers and federal cyber agencies did not declare that RSA-2048 broke overnight. It removed the last excuse for treating cryptographic inventory as a side project <a href="https://www.anthropic.com/news/joint-statement-post-quantum-cryptography">[2]</a><a href="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation">[4]</a>.

Organizations that wait until 2029 to map their legacy codebases will face an expensive, outage-prone scramble under simultaneous vendor, partner, and regulatory pressure. Engineering teams that deploy read-only discovery agents today—emitting a live CycloneDX CBOM, enforcing deterministic NIST IR 8547 triage, and gating every key or TLS mutation behind human sign-off—turn a multi-year blind spot into a predictable, auditable engineering backlog.

## Strategic Resources and Related Essays
- <a href="/blog/post/how-to-build-an-enterprise-ontology-from-scratch/">How to Build an Enterprise Ontology from Scratch: Step by Step</a>
- <a href="/blog/post/always-on-agents-event-driven-architecture/">Always-On Agentic Architecture: 24/7 AI Agents Without Token Waste</a>
- <a href="/blog/post/what-is-agent-harness-production/">The Anatomy of an Agent Harness in 2026</a>
- <a href="/blog/post/perimeter-isolation-mcp-data-contracts/">How We Protect Enterprise Databases from AI Agents</a>
- <a href="/blog/post/from-ai-user-to-agent-manager-cpf-accountability/">From AI User to Agent Manager: Every Agent Needs a Human Signing Off</a>

## References
1. <a href="https://startups.com.br/ciberseguranca/em-acao-conjunta-big-techs-fazem-apelo-por-criptografia">Joint Big Tech Appeal for Post-Quantum Cryptography (Portuguese: Em ação conjunta, big techs fazem apelo por criptografia pós-quântica)</a> — Leandro Miguel Souza, Startups.com.br (December 3, 2026).
2. <a href="https://www.anthropic.com/news/joint-statement-post-quantum-cryptography">Joint statement on transition to post-quantum cryptography</a> — Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, and Oracle, published by Anthropic (December 2–3, 2026).
3. <a href="https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities">Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities</a> — White House Office of the National Cyber Director (ONCD), NSA, and CISA (December 2026).
4. <a href="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation">NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems</a> — National Security Agency (December 2, 2026).
5. <a href="https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF">Immediate Actions to Push Toward Post-Quantum (NSA Cybersecurity Advisory PP-26-4956, Ver. 1.0)</a> — National Security Agency (December 2026).
6. <a href="https://www.cnbc.com/2026/12/03/tech-microsoft-anthropic-quantum-crypto-nsa-warning.html">Anthropic, Microsoft and others urge post-quantum encryption push after NSA warning</a> (alongside <a href="https://www.cnbc.com/2026/12/01/anthropic-ai-math-security-shortcut.html">Anthropic AI math security shortcut disclosure</a>) — CNBC (December 1 & December 3, 2026).
7. <a href="https://blog.cloudflare.com/post-quantum-eo-2026">The White House's post-quantum executive order is an important milestone (EO 14412)</a> — Sharon Goldberg and Vincent Voci, Cloudflare Blog (June 2026).
8. <a href="https://csrc.nist.gov/pubs/ir/8547/final">NIST IR 8547 Final: Transition to Post-Quantum Cryptography Standards</a> (with <a href="https://csrc.nist.gov/pubs/fips/203/final">FIPS 203 ML-KEM</a>, <a href="https://csrc.nist.gov/pubs/fips/204/final">FIPS 204 ML-DSA</a>, and <a href="https://csrc.nist.gov/pubs/fips/205/final">FIPS 205 SLH-DSA</a>) — National Institute of Standards and Technology (August 2024 & October 27, 2026).
9. <a href="https://cyclonedx.org/capabilities/cbom">OWASP CycloneDX Cryptography Bill of Materials (CBOM) Standard (v1.6+ / ECMA-424)</a> (with <a href="https://owasp.org/blog/2024/04/09/CycloneDX-v1.6-Released">OWASP CycloneDX v1.6 release announcement</a>) — OWASP Foundation & IBM Research (April 2024).
