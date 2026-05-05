# Exercise 3: Cortex Agents for Regulatory Intelligence

> **Prerequisites:** You must have completed Exercise 2 (Semantic Views). The semantic view `NORDKREDIT_DEMO.ANALYTICS.SV_BANKING_ANALYTICS` must exist before starting this exercise.

## Overview

NordKredit Bank's Head of Compliance has a recurring pain point: manual regulatory reporting takes **3 weeks per quarter**. Compliance officers spend days gathering data across systems, cross-referencing risk metrics, and assembling board reports — all while Finanstilsynet (Danish FSA) deadlines loom.

In this exercise, you will create a **Cortex Agent** that connects to the semantic view you built in Exercise 2. The agent combines your structured banking data with AI reasoning to answer complex compliance and analytics questions in natural language — turning weeks of manual work into minutes.

### What is a Cortex Agent?

A Cortex Agent is an AI-powered assistant that can:

- **Query structured data** through semantic views (your banking data from Exercise 2)
- **Apply multi-step reasoning** to break complex questions into sub-queries
- **Understand domain context** — in this case, Danish and EU financial regulation (DORA, MiFID II, PSD2, GDPR)
- **Format professional output** suitable for board reports, regulatory filings, and executive summaries

Think of it as giving your compliance team a senior analyst who has instant access to all of NordKredit's data and never sleeps.

---

## Task 1: Create the Cortex Agent

In this task, you will create a Cortex Agent configured for NordKredit Bank's compliance and analytics team.

### Instructions

Copy and paste the following prompt into Cortex Code:

```
Using the $cortex-agent skill, create a Cortex Agent for NordKredit Bank's compliance and analytics team.

Configuration:
- Name: NORDKREDIT_COMPLIANCE_AGENT
- System prompt: "You are a regulatory intelligence analyst for NordKredit Bank, a Danish financial institution regulated by Finanstilsynet (Danish FSA). You help compliance officers, risk managers, and business analysts answer questions about banking operations, customer portfolios, loan risk, and regulatory compliance. You have access to NordKredit's banking data through a semantic view. When answering questions, always consider Danish and EU regulatory context including GDPR, EU DORA, PSD2, and MiFID II. Format monetary values in DKK. Present data in clear tables when appropriate."
- Connect the semantic view NORDKREDIT_DEMO.ANALYTICS.SV_BANKING_ANALYTICS as a data source
- Model: Use the default model
```

### What to observe

- Cortex Code uses the `$cortex-agent` skill to handle the full creation workflow
- The agent is linked to the semantic view from Exercise 2 — this is how it accesses NordKredit's banking data
- The system prompt encodes domain knowledge about Danish financial regulation, ensuring contextually relevant answers

---

## Task 2: Test with Complex Analytical Questions

Now that the agent exists, let's test it with the kind of questions that currently take NordKredit's compliance team hours or days to answer.

### 2a: Loan Portfolio Risk Summary

Copy and paste the following prompt:

```
Ask the NORDKREDIT_COMPLIANCE_AGENT: "Generate a risk summary for our loan portfolio. Include NPL ratios by loan type, the total exposure in DKK, and flag any concentrations that might concern Finanstilsynet."
```

**What to observe:** The agent breaks a complex request into multiple data queries, calculates NPL (Non-Performing Loan) ratios, and interprets the results through a regulatory lens — flagging concentration risks that a Danish FSA supervisor would care about.

### 2b: Customer Segment Risk Analysis

Copy and paste the following prompt:

```
Ask the agent: "Which customer segments have the highest transaction volumes but the lowest average account balances? This could indicate overdraft risk."
```

**What to observe:** The agent correlates two different metrics (transaction volume and account balance) across customer segments. This type of cross-referencing analysis is exactly what takes compliance teams days to perform manually.

### 2c: AML Reporting

Copy and paste the following prompt:

```
Ask the agent: "Prepare a quarterly AML summary: how many alerts were raised, what percentage were resolved, and what are the most common alert types? Format this as a table suitable for a board report."
```

**What to observe:** The agent produces board-ready formatted output. Notice how the system prompt's instruction to "present data in clear tables" ensures professional formatting without additional prompting.

---

## Task 3: Agent-Assisted Regulatory Reporting

This is the capstone task. You will ask the agent to produce a full executive summary — the type of document that currently takes NordKredit's compliance team 3-5 days to draft.

### Instructions

Copy and paste the following prompt:

```
Ask the NORDKREDIT_COMPLIANCE_AGENT: "Draft an executive summary for the Q2 2026 board report on our digital banking operations. Include:
1. Customer growth by segment
2. Deposit and loan portfolio overview (in DKK)
3. Key risk indicators (NPL ratio, AML alert trends)
4. Regulatory compliance status (DORA readiness, MiFID II reporting)
5. Recommendations for the next quarter

Format this as a professional executive summary that could be presented to the board of directors."
```

### What to observe

- The agent queries multiple dimensions of data (customers, deposits, loans, risk, AML) and synthesises them into a single narrative
- Monetary values are formatted in DKK as specified in the system prompt
- The output includes regulatory context specific to Denmark and the EU
- Recommendations are grounded in the actual data, not generic boilerplate

### Discussion points

- How long would this report take to produce manually at your clients' organisations?
- What would the compliance team do with the extra time?
- How does the agent's domain-aware system prompt reduce hallucination risk compared to a generic AI assistant?

---

## What You Built

In this exercise, you turned NordKredit Bank's semantic view into an AI-powered regulatory intelligence tool. Here is the impact:

| Metric | Before (Manual) | After (Cortex Agent) |
|--------|-----------------|----------------------|
| Quarterly regulatory data gathering | 2 weeks | Seconds |
| Board report draft | 3-5 days | Minutes |
| Ad-hoc compliance queries | Hours (requires IT) | Real-time self-service |
| Cross-referencing risk data | 1-2 days | Automatic |

The Head of Compliance no longer needs to coordinate across teams and wait for IT to run queries. Compliance officers can ask questions in natural language and get regulatory-context-aware answers grounded in NordKredit's actual data — directly from Cortex Code.

---

## Key Takeaways

1. **Cortex Agents combine data + reasoning.** The semantic view provides structured access to data; the agent adds multi-step analytical reasoning on top.
2. **Domain-specific system prompts matter.** By encoding Danish regulatory context (Finanstilsynet, DORA, MiFID II), the agent produces answers that are immediately useful to compliance professionals.
3. **The value chain is cumulative.** Exercise 1 (data) feeds Exercise 2 (semantic view), which feeds Exercise 3 (agent). Each layer adds capability without replacing the previous one.
4. **Self-service analytics reduces bottlenecks.** Business users no longer depend on IT or data teams for ad-hoc queries — they get answers in real time.
