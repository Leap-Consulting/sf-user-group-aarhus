# Discovery Session - Meeting Minutes

**Customer:** NordKredit Bank A/S
**Partner:** LEAP
**Date:** 12 March 2026
**Location:** NordKredit Bank HQ, Kalvebod Brygge 32, Copenhagen
**Duration:** 2.5 hours

---

## Attendees

| Name | Title | Organisation |
|------|-------|--------------|
| Henrik Vestergaard | Chief Technology Officer | NordKredit Bank |
| Sofie Lindqvist | Head of Data & Analytics | NordKredit Bank |
| Lars Kjeldsen | Head of Compliance & Regulatory Affairs | NordKredit Bank |
| Mette Holm-Nielsen | VP Digital Banking | NordKredit Bank |
| Jakob Friis | Principal Consultant, Data & AI | LEAP |
| Anna-Marie Bech | Senior Cloud Architect | LEAP |

---

## Executive Summary

NordKredit Bank is a mid-to-large Danish retail and commercial bank with approximately 1.2 million customers and 85 branches nationwide. The bank is undergoing a strategic review of its data platform capabilities ahead of a Board presentation in Q3 2026 on their "Digital Transformation Roadmap." The CEO has specifically requested a demonstration of AI-powered analytics as part of that presentation.

LEAP was selected as the implementation partner for this initiative based on their recognised Snowflake expertise and prior engagements in the Nordic financial services sector.

Budget allocation of DKK 15-25M has been approved by the Executive Committee for data platform modernisation, pending Board confirmation of the roadmap in Q3.

---

## Current State & Pain Points

### Infrastructure & Cost

Henrik Vestergaard (CTO) opened the session with context on the current architecture:

> "We have been running our Oracle Data Warehouse for twelve years. Licence renewals alone cost us DKK 8M annually, and that number keeps climbing. The real problem is not just the cost — it is that we fundamentally cannot scale. When the business asks for real-time analytics, I have to tell them it will take six months and a hardware upgrade. That is not acceptable for a bank that wants to compete with the neobanks."

Key issues raised:
- Oracle DW licence costs escalating year over year
- On-premise infrastructure cannot scale elastically for peak demand (month-end, quarter-end reporting)
- No ability to support real-time analytics use cases
- ETL pipelines run overnight in a 6-hour batch window; failures are only discovered the next morning, and manual recovery takes an additional day
- Three critical ETL jobs have broken at least once per month for the past quarter

### Self-Service Analytics

Sofie Lindqvist (Head of Data & Analytics) described the bottleneck in her team:

> "I have a team of nine data engineers and analysts. On any given week, five of them are occupied fulfilling ad-hoc SQL requests from business users. A branch manager asks a simple question — 'How many mortgage applications did we process last month in Region Syd?' — and it takes two to three days before they get an answer. By then the question has changed. We need to give business users the ability to ask questions of the data themselves, without writing SQL and without waiting for my team."

Key issues raised:
- No self-service BI capability; all data requests go through IT
- Business users have zero direct access to query data
- Average turnaround for ad-hoc requests is 2-3 business days
- Data team spends over 50% of capacity on low-complexity, repetitive queries
- Existing dashboards are static PDF exports generated weekly

### Regulatory Compliance

Lars Kjeldsen (Head of Compliance & Regulatory Affairs) raised significant concerns around upcoming regulatory deadlines:

> "The EU Digital Operational Resilience Act — DORA — has an enforcement deadline of January 2025, and we are still not fully compliant on ICT risk reporting. Our regulatory reporting process is almost entirely manual. Each quarter it takes my team three weeks to compile, validate, and submit the reports to the Danish FSA. Three weeks. And we still find errors after submission. I need a way for my compliance analysts to query the data directly and generate reports without depending on IT for every extraction."

Key issues raised:
- EU DORA compliance deadline (January 2025) — gaps remain in ICT risk reporting and incident classification
- Quarterly regulatory reporting to the Danish Financial Supervisory Authority (Finanstilsynet) takes 3 weeks of manual effort
- Compliance team cannot query data without raising a ticket with IT
- Error rate in manually compiled reports is a reputational and regulatory risk
- Desire for AI-assisted report generation to accelerate and improve accuracy

### Digital Banking & Customer Experience

Mette Holm-Nielsen (VP Digital Banking) described the impact on branch operations:

> "Our branch managers are making decisions based on Excel reports that are two weeks old. Two weeks. A customer walks in to discuss their investment portfolio and the branch manager is looking at data from the middle of last month. We need real-time customer dashboards — portfolio performance, transaction patterns, product utilisation — available the moment a customer sits down. The neobanks are doing this. Our branches need to do this to stay relevant."

Key issues raised:
- Branch managers rely on Excel-based reports that are up to 2 weeks stale
- No real-time customer view available at branch level
- Customer 360 data is fragmented across core banking, CRM, and the data warehouse
- Desire for interactive dashboards showing portfolio, transactions, and product usage
- Mobile-accessible dashboards for relationship managers in the field

---

## Stakeholder Priorities Mapped to Enablement Exercises

Based on the discovery session, LEAP has identified the following mapping between stakeholder priorities and the proposed Cortex Code enablement lab exercises:

| Priority | Stakeholder | Enablement Exercise | Rationale |
|----------|------------|---------------------|-----------|
| Self-service analytics for business users | Sofie Lindqvist (Head of Data) | **Semantic Views** | Semantic Views enable business users to ask natural-language questions against governed data models, eliminating the ad-hoc SQL request backlog |
| AI-assisted regulatory reporting | Lars Kjeldsen (Head of Compliance) | **Cortex Agents** | Cortex Agents can automate regulatory report generation by querying structured data and producing formatted compliance outputs, reducing the 3-week manual cycle |
| Real-time customer dashboards for branches | Mette Holm-Nielsen (VP Digital Banking) | **Dynamic Tables + Streamlit** | Dynamic Tables provide continuously refreshed data pipelines, and Streamlit delivers interactive dashboards — together they replace stale Excel reports with live branch-level views |

---

## Urgency Drivers

1. **Board Presentation — Q3 2026:** The CEO has scheduled a Board presentation on the "Digital Transformation Roadmap" and has explicitly requested a live demonstration of AI-powered analytics capabilities. This creates a hard deadline for a working proof-of-concept.

2. **EU DORA Compliance:** While the formal deadline was January 2025, NordKredit is still closing gaps in ICT risk reporting. The FSA has indicated increased scrutiny of Danish banks throughout 2026. Demonstrating an automated, auditable reporting capability is a compliance priority.

3. **Competitive Pressure:** Neobank market share in Denmark has grown 14% year-over-year. Branch modernisation is a strategic imperative from the Executive Committee.

---

## Budget & Commercial Context

- **Approved Budget:** DKK 15-25M for data platform modernisation (subject to Board confirmation in Q3)
- **Funding Source:** Allocated from the 2026-2028 IT Strategic Investment Fund
- **Decision Timeline:** Business case to be finalised by end of Q2 2026; Board vote in Q3
- **Partner Selection:** LEAP was selected through a competitive process based on Snowflake platform expertise, Nordic financial services experience, and an existing framework agreement with NordKredit

---

## Next Steps

| Action | Owner | Target |
|--------|-------|--------|
| Schedule Cortex Code enablement lab (2-day format) | LEAP (Jakob Friis) | Week of 7 April 2026 |
| Prepare lab environment with NordKredit sample datasets | LEAP (Anna-Marie Bech) | Before lab date |
| Identify 2-3 NordKredit technical staff to attend lab | Sofie Lindqvist | Before lab date |
| Draft high-level architecture proposal for Board deck | LEAP + Henrik Vestergaard | End of April 2026 |
| Compile DORA gap analysis for compliance use case scoping | Lars Kjeldsen | Before lab date |

---

*Minutes recorded by Jakob Friis, LEAP*
*Distributed to attendees on 13 March 2026*
