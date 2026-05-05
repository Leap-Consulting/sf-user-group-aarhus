# Customer Brief: NordKredit Bank A/S

**Partner:** LEAP (Snowflake Implementation Partner)
**Region:** Denmark / Nordics
**Vertical:** Financial Services — Retail & Commercial Banking
**Date:** April 2026

---

## Company Overview

**NordKredit Bank A/S** (NordKredit) is a mid-to-large Danish universal bank headquartered in Copenhagen, with a 90-year history serving retail, commercial, and wealth management clients across Denmark.

| Attribute | Detail |
|---|---|
| **Founded** | 1936 |
| **Headquarters** | Kalvebod Brygge 45, 1560 Copenhagen V |
| **Revenue (2025)** | kr 14.2 billion |
| **Total Assets** | kr 310 billion |
| **Employees** | ~4,200 |
| **Customers** | 1.1 million retail; 28,000 commercial |
| **Branches** | 62 across Denmark |
| **Key Locations** | Copenhagen (HQ + IT centre), Aarhus (regional hub), Odense, Aalborg, Esbjerg, Roskilde |

NordKredit operates four business lines: **Retail Banking**, **Wealth Management & Private Banking**, **Mortgage Lending** (through subsidiary NordKredit Realkredit), and **Digital Banking** (mobile-first platform launched 2021). The bank holds a full banking licence issued by the Danish Financial Supervisory Authority (Finanstilsynet) and is a systemically important financial institution (SIFI) in Denmark.

---

## Key Stakeholders

| Name | Title | Role in Initiative |
|---|---|---|
| **Henrik Vestergaard** | Chief Technology Officer | Executive sponsor. Reporting directly to the CEO, Henrik owns the technology and data strategy and has board-level mandate to modernise the data platform within 12 months. |
| **Sofie Lindqvist** | Head of Data | Technical lead. Manages the 18-person data engineering team responsible for ETL pipelines, the data warehouse, and data quality. |
| **Lars Kjeldsen** | Head of Compliance & Regulatory Reporting | Business owner for regulatory and compliance reporting to Finanstilsynet, the ECB (via Danish National Bank), and ESMA. Currently the most vocal about manual reporting pain. |
| **Mette Holm-Nielsen** | VP, Digital Banking | Leads the digital banking product team. Needs real-time customer analytics and self-service dashboards to drive personalisation in the mobile app. |
| **Anders Brandt** | CISO | Security and data protection lead. Responsible for GDPR compliance, data classification, and ensuring CPR-nummer (DDMMYY-XXXX) data is handled according to Danish Data Protection Agency guidelines. |
| **Katrine Mller** | Head of Wealth Management Analytics | Key consumer of analytics. Her team of 12 analysts currently depends on SAS and manual Excel processes to generate client portfolio reports. |

---

## Technology Landscape

### Current State

| Layer | Technology | Notes |
|---|---|---|
| **Data Warehouse** | Oracle Exadata (on-premises, Aarhus data centre) | Installed 2014. Running Oracle 19c. Licence renewal due Q3 2026 — kr 22M annual cost. |
| **ETL / Integration** | Informatica PowerCenter 10.2, custom PL/SQL batch jobs | ~380 batch jobs run nightly. Average pipeline completion: 4.5 hours. Frequent failures on month-end. |
| **Analytics & BI** | SAS Enterprise Guide, SAS Visual Analytics, Microsoft Excel | SAS licences cost kr 8.5M/year. Only 35 trained users across the bank. Business users cannot self-serve. |
| **Reporting** | Manual extraction + Excel + email-based distribution | Regulatory reports are assembled manually by Lars Kjeldsen's 6-person team. Average turnaround: 3-4 weeks per quarterly submission. |
| **Core Banking** | Bankmaster (Temenos) | Mainframe-hosted. Real-time feeds not available — data is extracted via nightly batch. |
| **Digital Banking** | Custom platform on AWS (EKS, Aurora PostgreSQL) | Generates ~45 million events/day. Event data lands in S3 but is not integrated into the central warehouse. |
| **Data Governance** | Collibra (limited deployment), manual data dictionary in Confluence | CPR-nummer masking is handled inconsistently across systems. No automated classification. |

### Target State (Snowflake)

NordKredit has signed a Snowflake Enterprise agreement and completed a successful proof-of-concept on a subset of retail banking data. The lab environment uses the `NORDKREDIT_DEMO` database with three schemas — `RAW` (source-aligned ingestion), `ANALYTICS` (transformed, business-ready tables and semantic views), and `GOVERNANCE` (policies, classification, and audit) — containing representative data across customers, accounts, transactions, loans, AML alerts, and regulatory reports. The next phase — which this enablement lab supports — is to prove out four core capabilities before the full migration programme begins.

---

## Pain Points

### 1. Fragmented Data Foundation — No Unified View of the Customer

**Maps to Lab Exercise: Getting Started (Data Setup)**

NordKredit's data is spread across Oracle, Aurora PostgreSQL, S3 event logs, and flat-file feeds from Bankmaster. There is no single, governed dataset that joins retail accounts, mortgage positions, wealth portfolios, and digital interactions. Data engineers spend an estimated 60% of their time on data wrangling rather than value-adding work.

> *"We have 1.1 million customers and we cannot answer the simple question: how many unique customers do we actually have?"* — Sofie Lindqvist

### 2. Business Users Cannot Self-Serve Analytics

**Maps to Lab Exercise: Semantic Views**

The analytics team in Wealth Management (and across the bank) relies entirely on SAS-trained specialists or ad hoc SQL queries written by data engineers. Business users have no way to ask questions of the data in natural language or through a governed semantic layer. The result is a 2-3 week backlog for every analytics request, and widespread "shadow analytics" in uncontrolled Excel spreadsheets.

> *"My analysts are brilliant, but they spend their days waiting for data instead of advising clients."* — Katrine Mller

### 3. Regulatory Reporting Is Manual and Error-Prone

**Maps to Lab Exercise: Cortex Agents + Snowflake Intelligence**

Lars Kjeldsen's team manually assembles quarterly and annual regulatory reports for Finanstilsynet (Danish FSA), including capital adequacy (CRD IV/CRR), large exposures, liquidity coverage ratio (LCR), and anti-money laundering (AML) transaction monitoring summaries. The process involves extracting data from Oracle, cross-referencing in Excel, writing narrative commentary, and routing through email-based approval. Each submission cycle takes 3-4 weeks and is a significant audit risk.

> *"Every quarter I hold my breath. One formula error in a spreadsheet and we are explaining ourselves to the regulator."* — Lars Kjeldsen

### 4. No Real-Time Pipelines or Self-Service Dashboards

**Maps to Lab Exercise: Dynamic Tables + Streamlit**

The nightly batch cycle means that the digital banking team has no intra-day visibility into customer behaviour, transaction volumes, or fraud signals. Mette's team wants real-time (or near-real-time) dashboards showing mobile app engagement, payment flows, and card transaction anomalies — without filing a ticket with data engineering every time they need a new view.

> *"Our competitors show customers their spending insights in real time. We can't even show our own product managers yesterday's numbers until 10 AM."* — Mette Holm-Nielsen

---

## Regulatory Environment

NordKredit operates under a dense regulatory framework that directly impacts data architecture and governance decisions:

| Regulation | Relevance |
|---|---|
| **GDPR** (EU 2016/679) | CPR-nummer (Danish national ID, format DDMMYY-XXXX) is classified as a national identifier under GDPR Article 87 and the Danish Data Protection Act (Databeskyttelsesloven). Strict masking, access control, and audit logging required. |
| **Finanstilsynet (Danish FSA)** | Quarterly and annual prudential reporting, including CRD IV/CRR capital adequacy, LCR, NSFR, and large exposure reports. On-site inspections increasingly focus on data lineage and auditability. |
| **PSD2** (Payment Services Directive 2) | Open banking APIs must be supported. Transaction data sharing with licensed third parties requires robust consent management and data segregation. |
| **MiFID II** | Wealth management and investment advisory activities require best-execution reporting, suitability assessments, and full audit trails on client communications. |
| **EU DORA** (Digital Operational Resilience Act) | Effective January 2025. Requires ICT risk management, incident reporting, digital operational resilience testing, and third-party risk management for critical ICT providers — including cloud platforms like Snowflake. |
| **AML / 4th & 5th EU AML Directives** | Transaction monitoring, suspicious activity reporting (SAR) to Hvidvasksekretariatet (Danish FIU), and KYC processes are data-intensive and currently rely on batch processing. |

---

## Strategic Priorities

### The "Why Now"

In January 2026, NordKredit appointed a new CEO, **Jens Brge Faber**, formerly CTO of a leading Nordic fintech. Jens has issued a 12-month digital transformation mandate with a budget envelope of kr 15-25 million and three non-negotiable objectives:

1. **Retire the Oracle Exadata warehouse by Q1 2027** — the licence renewal (kr 22M/year) will not be approved.
2. **Deliver self-service analytics to 200+ business users** within 9 months — no more SAS dependency.
3. **Reduce regulatory reporting cycle time from 4 weeks to 5 business days** — ahead of the next Finanstilsynet on-site inspection scheduled for November 2026.

EU DORA compliance adds further urgency: NordKredit must demonstrate that its critical ICT services — including the data platform — meet operational resilience requirements. The legacy Oracle environment cannot satisfy DORA's incident reporting and third-party risk management mandates. Migrating to Snowflake with proper governance is a prerequisite for the bank's DORA compliance programme.

Jens has secured board approval for the migration programme and has personally committed to presenting progress — including a live AI-powered analytics demo — at the **Q3 2026 board meeting**. The enablement lab with LEAP is the first milestone: proving that Snowflake can address the four core pain points with working prototypes before the full programme is funded.

### Success Criteria for the Enablement Lab

| # | Objective | Measurable Outcome |
|---|---|---|
| 1 | Unified data foundation in Snowflake | Retail banking, mortgage, and digital event data loaded and queryable in a single environment |
| 2 | Self-service analytics via Semantic Views | Business users can ask natural-language questions about customer and portfolio data without writing SQL |
| 3 | AI-assisted regulatory reporting | A Cortex Agent can retrieve regulatory data, generate narrative commentary, and reduce reporting effort by 50%+ |
| 4 | Real-time pipeline + dashboard | A Dynamic Table pipeline with a Streamlit dashboard showing near-real-time transaction and engagement metrics |

### Timeline Pressures

- **June 2026:** LEAP enablement lab delivery (this engagement)
- **September 2026:** Board presentation — Jens presents migration business case with lab results and live AI demo
- **November 2026:** Finanstilsynet on-site inspection — improved reporting processes must be demonstrable
- **Q1 2027:** Oracle Exadata licence expiry — hard deadline for warehouse decommission

---

*This document is confidential and prepared for the LEAP + Snowflake enablement engagement. Distribution is limited to named stakeholders and the delivery team.*
