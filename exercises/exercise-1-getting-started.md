# Exercise 1: Getting Started

## Overview

In this exercise, you will set up your environment, load context about our fictional customer **NordKredit Bank** — a mid-sized Danish bank headquartered in Copenhagen — and use Cortex Code to generate a fully populated demo database with realistic Danish financial services data.

By the end of this exercise you will have:

- A working Cortex Code environment connected to Snowflake
- A `NORDKREDIT_DEMO` database with three schemas (`RAW`, `ANALYTICS`, `GOVERNANCE`)
- Realistic Danish banking data across six tables
- Experience asking natural-language business questions against live data

**Estimated effort:** 4 tasks, approx. 15–20 minutes

---

## Task 1: Upload & Orient

### What we're doing

Before we can use Cortex Code, we need to get the lab materials into Snowsight and verify the environment is ready.

### Instructions

1. Log in to your Snowflake account at your designated URL.
2. In the left sidebar, click **Projects** → **Worksheets & Workspaces**.
3. Click the **＋** button and select **Upload to Workspace**. Upload the entire `cortex-code-enablement-leap-DK` lab directory (the folder containing `assets/`, `exercises/`, etc.).
4. Once the upload completes, open the **Cortex Code** panel from the left sidebar (the Cortex Code icon).
5. In the Cortex Code chat, type a simple message to verify the environment is working:

```
What Snowflake role and warehouse am I currently using?
```

### Expected outcome

Cortex Code responds with your current role (e.g., `SYSADMIN` or your lab role) and the active warehouse. This confirms the connection is live and you are ready to proceed.

---

## Task 2: Read the Customer Context

### What we're doing

Every good engagement starts with understanding the customer. We have prepared a customer brief and discovery notes for NordKredit Bank. We will ask Cortex Code to read and summarize these documents so we have shared context for the rest of the lab.

### Instructions

Copy and paste the following prompt into Cortex Code:

```
Read the files assets/customer-brief.md and assets/discovery-notes.md. Summarize the key pain points and what NordKredit Bank needs from their data platform modernization.
```

### Expected outcome

Cortex Code reads both files and returns a concise summary covering NordKredit Bank's main challenges, which typically include:

- Legacy data warehouse struggling with increasing regulatory demands (DORA, MiFID II, AML/CFT)
- Slow and manual compliance reporting processes
- Siloed data across retail banking, lending, and risk departments
- Need for better data governance and lineage tracking
- Desire to modernize their analytics stack while maintaining strict Danish financial regulations

Review the summary and confirm it aligns with the brief. This context will guide the rest of the exercises.

---

## Task 3: Generate the Demo Database

### What we're doing

Now we will use Cortex Code to generate a complete demo database for NordKredit Bank. This is one of the most powerful capabilities of Cortex Code — generating realistic, domain-specific data from a natural-language description. The data will be localized to Denmark with Danish names, addresses, currency (DKK), and financial products typical of a Danish bank.

### Instructions

Copy and paste the following prompt into Cortex Code:

```
Based on the customer brief for NordKredit Bank, create a demo database called NORDKREDIT_DEMO with three schemas: RAW, ANALYTICS, and GOVERNANCE.

In the RAW schema, create and populate these tables with realistic Danish banking data:
- CUSTOMERS (500 rows): Danish names, CPR-nummer format (DDMMYY-XXXX), addresses in Copenhagen/Aarhus/Odense/Aalborg, segments (Retail/Premium/Private Banking), account open dates
- ACCOUNTS (800 rows): savings, checking, mortgage, investment accounts linked to customers, balances in DKK
- TRANSACTIONS (5000 rows): deposits, withdrawals, transfers, bill payments, card purchases with Danish merchant names, amounts in DKK, dates spanning last 12 months
- LOANS (300 rows): mortgage, personal, business loans with NPL status, interest rates, outstanding balances in DKK
- AML_ALERTS (50 rows): suspicious activity alerts with risk scores, alert types (structuring, unusual pattern, high-value), resolution status
- REGULATORY_REPORTS (20 rows): quarterly compliance reports with status (submitted/pending/overdue), report types (DORA, MiFID II, AML/CFT)

Include some intentional data quality issues: 5% null values in customer emails, some duplicate transactions, a few loans with negative balances.
```

### Expected outcome

Cortex Code generates and executes a series of SQL statements that:

1. Create the `NORDKREDIT_DEMO` database
2. Create the `RAW`, `ANALYTICS`, and `GOVERNANCE` schemas
3. Create all six tables with appropriate column types
4. Insert the specified number of rows with realistic Danish data

You should see Danish names (e.g., Lars Jensen, Mette Andersen), addresses in major Danish cities, amounts in DKK, and Danish merchant names (e.g., Netto, Føtex, Matas). The data will also include intentional quality issues that we will investigate in later exercises.

> **Note:** The generation may take a minute or two depending on table sizes. If Cortex Code splits the work across multiple steps, let it complete all of them before moving on.

After generation completes, you can verify the data by asking:

```
Show me a row count for each table in the NORDKREDIT_DEMO.RAW schema.
```

You should see counts approximately matching the targets (500 customers, 800 accounts, 5000 transactions, 300 loans, 50 AML alerts, 20 regulatory reports).

---

## Task 4: Explore with Business Questions

### What we're doing

With the database populated, we will now ask business questions in natural language to explore the data — just as a consultant or banker would during a real engagement. This demonstrates how Cortex Code translates business questions into SQL and returns actionable results.

### Instructions

**Question 1 — Customer Segments & Deposits**

Copy and paste the following prompt:

```
How many customers does NordKredit Bank have in each segment? What is the total deposit balance across all accounts?
```

You should see a breakdown by segment (Retail, Premium, Private Banking) with customer counts, plus an aggregate deposit balance in DKK.

**Question 2 — Top Customers by Transaction Volume**

Copy and paste the following prompt:

```
Show me the top 10 customers by total transaction volume in the last 6 months. Include their segment and city.
```

You should see a ranked table of the top 10 customers with their names, segments, cities, and total transaction amounts in DKK.

### Expected outcome

Both queries return formatted results. Take a moment to review the data:

- Do the segment distributions look realistic for a Danish bank?
- Are the transaction volumes reasonable for the customer segments?
- Do the city distributions reflect major Danish population centres?

This kind of quick, conversational exploration is what makes Cortex Code valuable in customer-facing situations — you can go from raw data to business insights in seconds without writing any SQL yourself.

---

## Summary

In this exercise you:

- **Set up** your Snowsight workspace and verified Cortex Code connectivity
- **Loaded context** about NordKredit Bank from the customer brief and discovery notes
- **Generated** a complete `NORDKREDIT_DEMO` database with six tables of realistic Danish banking data
- **Explored** the data using natural-language business questions

You are now ready for **Exercise 2**, where we will dive into data profiling and quality analysis.
