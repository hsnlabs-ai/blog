---
title: "human.md: Where AI Autonomy Stops and Humans Approve"
date: "2026-12-24"
category: Future of Work
tags:
  - future-of-work
  - human-md
  - ai-governance
  - human-in-the-loop
  - agentic-ai
  - enterprise-ai
keywords:
  - human md
  - humans md
  - human in the loop ai
  - ai agent approval limits
  - enterprise ai governance
  - leveson hsnlabs
  - hugo s nascimento
description: "Plain-text human.md files sketch where AI agents ought to pause, yet only live system controls stop unapproved actions across ERP and payroll."
author: Hugo S. Nascimento
image: assets/images/posts/human-md-the-boundary-between-ai-autonomy-and-human-approval/cover.webp
canvas_banner: true
tldr: Plain-text human.md rules expose where AI needs stops, yet 60% of firms still cannot halt a misbehaving agent.
tldr_points:
- AGENTS.md powers 60k projects, while human.md stays a voluntary text agreement without runtime blocking.
- Kiteworks finds 59% claim human review while 79% lack kill switches; 38% of PR rejections stem from reviewer abandonment.
---

*Reading time: 7 minutes. Author: Hugo S. Nascimento.*

<!-- more -->

*Context: Over ten years of building B2B software and running more than one million live human-agent interactions since 2023 at Eva People and hsnlabs across enterprises including Deloitte, Santander, Softplan, and Caju, I keep seeing the same boardroom gap. Teams wire AI into ERP, payroll, and finance pipelines at full speed, then discover too late that nobody drew a hard line between machine autonomy and executive sign-off.*

No CFO hands a new manager a corporate card with nothing more than a sticky note on the desk asking them to spend wisely and call a VP before big commitments. Without a hard spending limit and merchant lock on the card, that note vanishes under pressure on the first busy Friday of month-end close.

Yet that is how most enterprises deploy AI agents across finance, HR, procurement, and support. Software gets live credentials to query accounts, draft invoices, email vendors, and post ledger updates with no enforceable approval boundaries in place.

In recent months, `human.md` has gained traction as a way to map that line. For CEOs, CFOs, and operating leaders, knowing what the convention clarifies—and what it cannot enforce alone—prevents mistaking a written memo for a production control.

---

## The manual on the desk

To understand `human.md`, start with the sibling convention that swept engineering teams first. Software teams began placing a plain-text file called `AGENTS.md` inside code repositories to orient AI coding tools.

Now backed by the Linux Foundation's Agentic AI Foundation, the <a href="https://agents.md/">open AGENTS.md format</a> is used across more than 60,000 open-source projects. Think of it as the Day-One employee manual left on a desk: it explains where files live, which tools exist, and how work gets checked before handoff.

<figure class="article-editorial-figure landscape">
  <img src="../../assets/images/posts/human-md-the-boundary-between-ai-autonomy-and-human-approval/agents-md-spec.webp" alt="Official AGENTS.md specification page showing adoption across over 60,000 open-source projects" width="1200" height="750" loading="lazy">
  <figcaption class="editorial-caption">AGENTS.md established a shared Day-One onboarding manual for AI agents across more than 60,000 projects under the Linux Foundation.</figcaption>
</figure>

A similar push hit the open web with `/llms.txt`, a plain-text guide summarizing websites for AI models. BuiltWith tracked more than 844,000 websites publishing the file, and <a href="https://ahrefs.com/blog/what-is-llms-txt/">Ahrefs' study of 137,000 domains</a> found 28% had adopted it.

Notice what both files leave unanswered. `AGENTS.md` and `/llms.txt` orient a model inside technical workspaces; they do not define executive boundaries around cash, payroll, or legal liability. Neither tells an agent when to stop, call a named leader, and wait for sign-off.

---

## The other half of the contract

That missing half fueled community projects around `human.md` and `HUMANS.md`. Instead of teaching agents folder layout, these files spell out the human side of the operating agreement in plain language.

The sharpest spec in this wave is <a href="https://humansmd.dev/">HUMANS.md Draft 0.3</a>, built around one crisp line: "AGENTS.md is for your codebase. HUMANS.md is for you." It lets an operator specify when an agent may interrupt, how non-blocking questions batch until task completion, and which reversible choices run autonomously before reporting back—while explicitly warning that preferences never grant permissions.

<figure class="article-editorial-figure landscape">
  <img src="../../assets/images/posts/human-md-the-boundary-between-ai-autonomy-and-human-approval/humans-md-spec.webp" alt="HUMANS.md landing page displaying interruption rules, batched questions, and reversible choice settings" width="1200" height="750" loading="lazy">
  <figcaption class="editorial-caption">HUMANS.md flips the lens from codebase instructions to human attention rules, batched questions, and interruption boundaries.</figcaption>
</figure>

Alongside it, the <a href="https://github.com/hehamalainen/Humans.md">Humans.md protocol on GitHub</a> flags hard stop points before actions touch billing, security, credentials, or record deletion, noting plainly that the file is a social contract rather than a technical sandbox. Meanwhile, <a href="https://github.com/human-md/human.md">human-md/human.md</a> translates AI-built code into plain-English visual workflow maps for non-programmers, and <a href="https://github.com/thellmwhisperer/human.md">thellmwhisperer/human.md</a> defines allowed hours and session limits so coding agents know when to pause.

That instinct is healthy for any leadership team. It strips away jargon and forces technology and operations to agree on one readable page where autonomy stops and human sign-off begins.

---

## Why paper never blocks execution

Here is the reality check executives cannot skip: a plain-text `.md` file is a polite reminder on paper, never an access control. Leaving it in a folder will not lock a wire transfer, freeze a payroll run, or block an API call if the model misreads an instruction.

Even the public web proved how fast voluntary markdown hits a wall. In Ahrefs' log analysis of roughly 38,000 domains hosting a valid `/llms.txt`, 97% received zero requests in a single month, and no major AI provider formally honors the file. Inside live corporate systems, relying on text alone creates immediate balance-sheet exposure.

Telemetry from 2026 shows how wide that enforcement gap runs. In <a href="https://kiteworks.com/cybersecurity-risk-management/ai-agent-data-governance-why-organizations-cant-stop-their-own-ai">Kiteworks' 2026 Forecast Report</a>, 59% of surveyed organizations have human-in-the-loop oversight in place, yet 63% cannot enforce purpose limits on what agents are authorized to do.

<figure class="article-editorial-figure landscape">
  <img src="../../assets/images/posts/human-md-the-boundary-between-ai-autonomy-and-human-approval/kiteworks-kill-switch-gap.webp" alt="Kiteworks 2026 AI agent governance report highlighting that 63 percent cannot enforce purpose limits and 60 percent cannot halt a misbehaving agent" width="1200" height="750" loading="lazy">
  <figcaption class="editorial-caption">Kiteworks 2026 telemetry exposes the enforcement gap: 60% of firms cannot halt a misbehaving agent and 63% cannot enforce purpose limits.</figcaption>
</figure>

Braking controls are just as thin. Sixty percent of surveyed firms in that forecast cannot quickly terminate a misbehaving agent, and <a href="https://www.kiteworks.com/cybersecurity-risk-management/ai-governance-gap-widens-2026/">Kiteworks' 2026 Annual Survey Report</a> later measured the share lacking a formal automated kill switch at 79%.

When limits live in a policy memo while the payment portal stays wide open, losses become a matter of volume. As we showed in <a href="/blog/post/from-ai-user-to-agent-manager-cpf-accountability/">moving from AI user to agent manager</a> and <a href="/blog/post/when-an-ai-agent-fails-who-is-accountable/">who is accountable when an AI agent fails</a>, real accountability needs hard locks at the execution layer.

---

## The hidden failure of approving everything

Once leaders see text alone cannot contain risk, many swing to the opposite extreme and demand human sign-off on every step. That sounds prudent on a slide, but in daily operations it destroys both throughput and vigilance.

Empirical data from the <a href="https://arxiv.org/html/2512.04123v1">Measuring Agents in Production study</a> and <a href="https://addyosmani.com/blog/agentic-code-review/">Addy Osmani's analysis of agentic code review</a> explains why. Even though 68% of deployed agents execute at most 10 steps before requiring human intervention and 74% rely primarily on human evaluation, a <a href="https://arxiv.org/html/2601.15195">companion 2026 study of 33,000 agent-authored pull requests</a> found that reviewer abandonment—PRs closed without meaningful human engagement—accounted for 38% of rejections.

Sending a finance controller or HR lead fifty routine pings before noon turns oversight into reflex rubber-stamping. People click approve just to clear the queue.

Anthropic's December 2026 internal telemetry in <a href="/blog/post/eight-agents-per-employee-ten-weeks-to-audit-one/">eight agents per employee with a ten-week audit queue</a> shows how quickly oversight breaks down under volume. One internal agent team fired 61,435 permission requests in a single day, while across unowned tasks, voluntary human sign-ups stayed below 3% until Anthropic assigned an explicit rotating owner.

Making managers sign off on routine noise guarantees they miss the one exception that threatens cash or compliance. Protecting attention starts with clear single-owner lines mapped in an <a href="/blog/post/ai-ownership-org-chart-single-vs-shared-accountability/">executive AI ownership org chart</a>.

---

## Three authority bands for the C-suite

To escape the trap between unchecked autonomy and approval gridlock, leadership should apply the same spending discipline already used for corporate cards and check signing. Every action an agent can attempt belongs in one of three bands before launch.

<figure class="article-editorial-figure landscape">
  <img src="../../assets/diagrams/human-md-autonomy-limits-en.png" alt="Diagram showing human.md text routed through a System Gate into Bounded Cap, Human Sign-off, and Hard Block" width="1200" height="675" loading="lazy">
  <figcaption class="editorial-caption">Enterprise authority architecture: plain-text rules declare policy intent while a live system gate enforces bounded caps, owner pauses, and hard blocks.</figcaption>
</figure>

**Tier 1: Bounded Cap** covers low-stakes, reversible daily work. Like a petty-cash float with automated monthly reconciliation, the agent queries records, drafts memos, triages tickets, and reconciles routine items inside strict dollar and volume ceilings enforced by software.

**Tier 2: Human Sign-off** protects moves that shift cash, alter pricing, touch employment terms, or bind the business externally. The agent builds the full evidence packet, pauses before writing to production, and waits for a named owner to approve or reject.

**Tier 3: Hard Block** seals critical doors no prompt should ever open. Bulk record deletion, admin permission edits, bank routing changes, or mass customer data exports remain blocked outright at the permission layer.

<div class="table-responsive">
<table>
  <thead>
    <tr>
      <th>Function</th>
      <th>Tier 1: Bounded Cap</th>
      <th>Tier 2: Human Sign-off</th>
      <th>Tier 3: Hard Block</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Finance</strong></td>
      <td>Reconcile feeds and post recurring items under a $1,000 cap</td>
      <td>Release payouts to new vendors or change terms above threshold</td>
      <td>Edit destination bank routing, reverse tax filings, or delete ledgers</td>
    </tr>
    <tr>
      <td><strong>HR &amp; Payroll</strong></td>
      <td>Screen applicants, answer policy questions, and draft leave plans</td>
      <td>Approve severance math, off-band pay edits, or statutory filings</td>
      <td>Change payroll bank details, terminate staff unilaterally, or export full payroll</td>
    </tr>
    <tr>
      <td><strong>Procurement</strong></td>
      <td>Quote routine items and reorder supplies inside active contracts</td>
      <td>Sign addenda, onboard unvetted vendors, or accept price hikes</td>
      <td>Bypass bidding rules, create vendors, or place orders without a cost center</td>
    </tr>
    <tr>
      <td><strong>Support</strong></td>
      <td>Share order status, update verified addresses, and log tickets</td>
      <td>Issue credits above cap, grant exceptions, or send legal notices</td>
      <td>Query unrelated tenants, cancel accounts in bulk, or alter billing plans</td>
    </tr>
  </tbody>
</table>
</div>

Sorting workflows into these three bands cuts the screen-checking drag explored in <a href="/blog/post/openai-skydive-end-of-busywork/">ending screen busywork</a> and keeps executive oversight sharp as <a href="/blog/post/agent-fleets-vs-headcount-singularity-org-chart-2027/">agent fleets scale against headcount</a>.

---

## From static text to live control

A clean `human.md` charter still belongs in the boardroom because it aligns Finance, HR, Legal, and IT in plain English. Yet it only protects the balance sheet once those written lines become live software locks standing between the agent and your ERP, payroll engine, and bank.

```mermaid
flowchart LR
    A["human.md Text<br>Plain-English Charter"] --> B["Process Owner &amp; Bands<br>Three Authority Tiers"]
    B --> C{"Live System Gate<br>Before Production Write"}
    C -->|"Tier 1: Bounded Cap"| D["Autonomous Run<br>Full Audit Trail"]
    C -->|"Tier 2: Sign-off"| E["Named Owner Pause<br>Approve or Reject"]
    C -->|"Tier 3: Hard Block"| F["Immediate Denial<br>Security Alert"]
```

At hsnlabs, we turn written intent into live enforcement across three connected layers. First, we map process ownership, authority bands, and expected ROI across the ten blocks of <a href="https://hsnlabs.ai/en/canvas/">The Agentic Canvas™</a>.

Next, <a href="https://hsnlabs.ai/en/leveson/">Leveson</a> converts those business rules into runtime approval gates, pause checkpoints, and hard blocks across ERP, payroll, and finance systems so unauthorized writes stop cold and every saved hour ties to verifiable ROI. Teams ready to launch their first governed workflow in days validate the stack inside the <a href="https://hsnlabs.ai/en/bootcamp/">hsnlabs Agentic Bootcamp™</a>.

---

## Frequently asked questions

### Does a human.md file replace ERP or banking permission controls?

No. Conventions like `human.md` and `HUMANS.md` state in plain English when an agent should pause and ask, but they carry zero blocking power if underlying system credentials stay wide open. Real safety needs runtime gates outside the text that refuse unapproved writes automatically.

### How does human.md differ from AGENTS.md?

`AGENTS.md` guides coding agents across more than 60,000 open-source projects under the Linux Foundation to show how technical repositories work. By contrast, `human.md` and `HUMANS.md` focus on human attention, defining interruption rules, batched questions, and actions requiring executive sign-off.

### How do executives stop reviewers from rubber-stamping AI alerts?

By keeping routine noise out of the approval inbox. Routing reversible work to Tier 1 Bounded Caps and sealing Tier 3 Hard Blocks in code ensures managers only review material Tier 2 decisions, cutting the overload behind the 38% reviewer abandonment rate seen in agent pull requests.

### Where should a leadership team start next week?

Pick the three workflows closest to cash, payroll, or customer contracts. Assign one named owner per process, sort every possible action into the three authority bands, and run a live test verifying that system controls halt the agent when a threshold is crossed.

---

## Strategic resources and related posts

- <a href="/blog/post/ai-ownership-org-chart-single-vs-shared-accountability/">The AI Ownership Org Chart: Single vs. Shared</a>
- <a href="/blog/post/eight-agents-per-employee-ten-weeks-to-audit-one/">Eight Agents per Employee: Ten Weeks to Audit One</a>
- <a href="/blog/post/openai-skydive-end-of-busywork/">OpenAI Launches Skydive and Ends Screen Busywork</a>
- <a href="/blog/post/from-ai-user-to-agent-manager-cpf-accountability/">From AI User to Agent Manager: Every Agent Needs a Human Signing Off</a>
- <a href="/blog/post/when-an-ai-agent-fails-who-is-accountable/">AI Agent Accountability: Who Is Accountable When S*** Happens?</a>
- <a href="/blog/post/agent-fleets-vs-headcount-singularity-org-chart-2027/">Agent Fleets vs. Headcount: Sam Altman's Singularity and the 2027 Org Chart</a>
