# Cortex Code Hands-On Lab — Financial Services

## Getting started:
- Create your Snowflake free trial (with cortex code enabled) using this link: https://signup.snowflake.com/cortex-code?utm_source=docs&utm_medium=docs&utm_campaign=-us-en-all&utm_content=-admin-trial-account-current-limitations-for-trial-accounts

## Overview

Welcome to the Cortex Code hands-on lab for LEAP Denmark. In this session, you'll experience how Cortex Code — Snowflake's AI coding agent — can accelerate data platform delivery for financial services customers.

You'll work through a realistic scenario for **NordKredit Bank**, a fictional Danish bank struggling with legacy analytics infrastructure. Using only natural-language prompts, you'll build semantic views, AI agents, real-time data pipelines, and interactive dashboards — all inside Snowflake.

**Duration:** ~2 hours | **Exercises:** 4 | **Platform:** Cortex Code in Snowsight (browser)

---

## Your Customer

| Detail | Value |
|--------|-------|
| Company | NordKredit Bank A/S |
| Industry | Retail Banking, Wealth Management, Digital Banking |
| Headquarters | Copenhagen, Denmark |
| Revenue | DKK 4.2 billion |
| Employees | ~2,800 |
| Locations | Copenhagen, Aarhus, Odense, Aalborg |
| Key Challenge | Legacy Oracle DW, manual ETL, no self-service analytics |
| Regulatory Context | GDPR, EU DORA, PSD2, MiFID II, Danish FSA (Finanstilsynet) |

---

## What You'll Build Today

1. **Demo Database** — Generate a complete banking dataset with Danish-localized data (customers, accounts, transactions, loans, AML alerts)
2. **Semantic View** — Enable business users to query banking data in plain language via Cortex Analyst
3. **Cortex Agent** — Create an AI-powered compliance assistant that drafts regulatory reports in minutes
4. **Real-Time Pipelines & Dashboard** — Build Dynamic Table pipelines and a Streamlit branch performance dashboard

---

## Lab Structure

| # | Exercise | Topic | Time |
|---|----------|-------|------|
| 1 | [Getting Started](exercises/exercise-1-getting-started.md) | Environment setup & data generation | ~30 min |
| 2 | [Semantic Views](exercises/exercise-2-semantic-views.md) | Self-service analytics with Cortex Analyst | ~25 min |
| 3 | [Cortex Agents](exercises/exercise-3-cortex-agents.md) | AI-assisted regulatory reporting | ~25 min |
| 4 | [Dynamic Tables & Streamlit](exercises/exercise-4-dynamic-tables-streamlit.md) | Real-time pipelines & dashboards | ~30 min |

---

## Getting Started

### Step 1: Access the Lab Environment

1. Open your browser and navigate to the lab Snowflake account URL (provided by your session organizer)
2. Log in with your assigned credentials
3. You should see the Snowsight interface

### Step 2: Open Cortex Code

1. Look for the Cortex Code icon in the Snowsight sidebar (left panel)
2. Click it to open the Cortex Code chat interface
3. Verify it's working by typing: `What databases do I have access to?`

### Step 3: Upload Lab Files

1. In Snowsight, open the **Projects** panel (folder icon in the sidebar)
2. Create a new project or use an existing one
3. Upload this entire lab directory — especially the `assets/` folder containing `customer-brief.md` and `discovery-notes.md`
4. Cortex Code will read these files as context for generating solutions

### Step 4: Begin Exercise 1

Open [Exercise 1: Getting Started](exercises/exercise-1-getting-started.md) and follow the instructions.

---

## Assets Included

```
cortex-code-enablement-leap-DK/
├── README.md                          ← You are here
├── presenter-guide.md                 ← Guide for presenters
├── presenter-guide.html               ← HTML version (open in browser)
├── assets/
│   ├── customer-brief.md              ← NordKredit Bank company profile
│   └── discovery-notes.md             ← Stakeholder meeting notes
├── exercises/
│   ├── exercise-1-getting-started.md  ← Environment setup & data generation
│   ├── exercise-2-semantic-views.md   ← Self-service analytics
│   ├── exercise-3-cortex-agents.md    ← AI-assisted regulatory reporting
│   └── exercise-4-dynamic-tables-streamlit.md ← Pipelines & dashboards
├── html/                              ← Pre-rendered HTML versions
│   ├── README.html
│   ├── exercise-1-getting-started.html
│   ├── exercise-2-semantic-views.html
│   ├── exercise-3-cortex-agents.html
│   └── exercise-4-dynamic-tables-streamlit.html
└── Cortex_Code_Enablement_LEAP_DK.pptx ← Presentation deck
```

---

## How This Lab Works

Every exercise uses **copy-paste prompts**. You don't need to write any code — you paste a natural-language prompt into Cortex Code, and it generates SQL, pipelines, dashboards, and reports for you.

The prompts reference the files in `assets/` — the **customer brief** and **discovery notes** — which give Cortex Code the context it needs to generate solutions specific to NordKredit Bank's scenario.

---

## Key Concepts

| Concept | Description |
|---------|-------------|
| **Cortex Code** | Snowflake's AI coding agent. Understands your data catalog, generates and executes SQL, builds pipelines and dashboards. |
| **Semantic View** | A business-friendly layer over your data. Defines dimensions, measures, and synonyms so users can query in plain language via Cortex Analyst. |
| **Cortex Agent** | An AI agent that combines semantic views with domain-specific instructions to answer complex questions and generate reports. |
| **Dynamic Tables** | Declarative SQL pipelines. You write a SELECT statement and Snowflake keeps the results fresh automatically. No scheduler, no ETL code. |
| **Streamlit in Snowflake** | Build interactive Python dashboards deployed directly inside Snowflake. No external servers needed. |
| **Skills** | Pre-built expert playbooks that extend Cortex Code with domain-specific knowledge. 26 bundled skills + partners can create their own. |

---

## Regulatory Context

| Regulation | Relevance |
|-----------|-----------|
| GDPR | Personal data protection — PII classification & masking |
| EU DORA | Digital Operational Resilience Act — ICT risk management for financial entities |
| PSD2 | Payment Services Directive 2 — open banking & transaction security |
| MiFID II | Markets in Financial Instruments Directive — investment services reporting |
| Danish FSA (Finanstilsynet) | National financial supervisory authority |

---

## After the Session

- **Reuse with real customers:** Replace `customer-brief.md` with your actual client's context and re-run the prompts
- **Explore more skills:** Cortex Code has 26 bundled skills covering AI/ML, data engineering, governance, and more — type `$skill-name` to invoke any skill
- **Create custom skills:** Build your own proprietary skills encoding LEAP's methodologies and domain expertise
- **Schedule a deeper workshop:** Go deeper on any specific topic (governance, machine learning, cost optimization) with your team
