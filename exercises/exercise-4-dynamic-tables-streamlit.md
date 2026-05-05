# Exercise 4: Real-Time Pipelines & Dashboards

**Dynamic Tables + Streamlit in Snowflake**

> **Scenario:** NordKredit Bank's VP of Digital Banking is frustrated — branch managers rely on Excel reports that are **2 weeks stale**. Manual ETL jobs run overnight and break frequently. In this exercise, you'll replace that entire workflow with declarative pipelines and a live dashboard, built entirely through Cortex Code prompts.

---

## Pipeline Architecture

Before we start, here's what we're building:

```
RAW.CUSTOMERS ──────→ DT_STG_CUSTOMERS ──┐
RAW.TRANSACTIONS ───→ DT_STG_TRANSACTIONS ──┼──→ DT_CUSTOMER_360
RAW.ACCOUNTS ───────→ DT_STG_ACCOUNTS ──┘   ├──→ DT_BRANCH_PERFORMANCE
RAW.LOANS ──────────────────────────────────┼──→ DT_RISK_DASHBOARD
RAW.AML_ALERTS ─────────────────────────────┘
```

- **Staging layer** cleans and normalizes raw data
- **Mart layer** joins staging tables into business-ready views
- **Streamlit dashboard** reads from mart tables in real time
- **No scheduler. No ETL code. No cron jobs.** Snowflake handles it all.

---

## Task 1: Create Staging Dynamic Tables

### What Are Dynamic Tables?

Dynamic Tables are Snowflake's declarative approach to data pipelines. Instead of writing ETL code, scheduling jobs, and managing dependencies, you simply write a `SELECT` statement describing what the table should look like. Snowflake automatically:

- Detects changes in source data
- Refreshes the table within your specified `TARGET_LAG`
- Manages the full dependency graph (DAG) between tables

Think of it as **"views that materialize themselves."**

### Prompt — Copy and Paste into Cortex Code

```
Create Dynamic Tables in NORDKREDIT_DEMO.ANALYTICS for a real-time banking analytics pipeline. Start with staging tables:

1. DT_STG_CUSTOMERS: Clean and normalize data from NORDKREDIT_DEMO.RAW.CUSTOMERS
   - Trim names, standardize segments, parse dates
   - TARGET_LAG = '10 minutes'

2. DT_STG_TRANSACTIONS: Clean transaction data from NORDKREDIT_DEMO.RAW.TRANSACTIONS
   - Standardize transaction types, validate amounts, cast dates
   - TARGET_LAG = '10 minutes'

3. DT_STG_ACCOUNTS: Normalize account data from NORDKREDIT_DEMO.RAW.ACCOUNTS
   - Standardize account types, clean balances
   - TARGET_LAG = '10 minutes'

Use warehouse COMPUTE_WH for all Dynamic Tables.
```

### What to Look For

- Cortex Code generates `CREATE OR REPLACE DYNAMIC TABLE` statements
- Each table has a `TARGET_LAG` — this is the maximum staleness allowed
- The SQL inside is a plain `SELECT` — no merge logic, no incremental handling
- Snowflake determines automatically whether to do full or incremental refresh

---

## Task 2: Create Mart Dynamic Tables

### How the DAG Forms Automatically

When a Dynamic Table references another Dynamic Table in its `SELECT`, Snowflake automatically builds a dependency graph. The mart tables below reference the staging tables from Task 1 — Snowflake knows to refresh staging first, then marts. You never wire this up manually.

### Prompt — Copy and Paste into Cortex Code

```
Now create mart-level Dynamic Tables that join the staging tables for business analytics:

1. DT_CUSTOMER_360: Complete customer view
   - Join customers with their accounts and transaction summaries
   - Include: customer_id, name, segment, city, total_balance, transaction_count, avg_transaction_amount, last_transaction_date
   - TARGET_LAG = '5 minutes'

2. DT_BRANCH_PERFORMANCE: Branch/city-level KPIs
   - Aggregate by city: total_customers, total_deposits, total_withdrawals, net_flow, avg_balance, active_customer_count
   - TARGET_LAG = '5 minutes'

3. DT_RISK_DASHBOARD: Real-time risk metrics
   - Join with loans and AML alerts
   - Include: NPL ratio, total exposure, alert count by status, high-risk customer count
   - TARGET_LAG = '5 minutes'

All in NORDKREDIT_DEMO.ANALYTICS using COMPUTE_WH.
```

### What to Look For

- Mart tables reference `DT_STG_*` tables, not the raw tables
- `TARGET_LAG = '5 minutes'` is tighter than staging — mart data is never more than 5 minutes behind staging
- The `DT_RISK_DASHBOARD` joins across multiple staging tables plus raw loan/AML data
- Snowflake manages the entire refresh order automatically

---

## Task 3: Build a Streamlit Dashboard

### Streamlit in Snowflake

Streamlit in Snowflake lets you build interactive Python dashboards that run **inside Snowflake** — no external servers, no data movement, no separate infrastructure. Branch managers get a live dashboard they can access through Snowsight, with filters, charts, and tables that query the Dynamic Tables directly.

### Prompt — Copy and Paste into Cortex Code

```
Create a Streamlit dashboard in Snowflake for NordKredit Bank branch managers. Use data from the Dynamic Tables in NORDKREDIT_DEMO.ANALYTICS.

Requirements:
- Title: "NordKredit Bank — Branch Performance Dashboard"
- KPI cards at the top: Total Customers, Total Deposits (DKK), Net Cash Flow (DKK), Active Accounts
- Sidebar filters: City (Copenhagen, Aarhus, Odense, Aalborg, All), Customer Segment, Date Range
- Chart 1: Bar chart showing total deposits by city
- Chart 2: Line chart showing transaction volume trends over time (monthly)
- Chart 3: Pie chart showing customer distribution by segment
- Table: Top 20 customers by lifetime value (from DT_CUSTOMER_360)
- Format all monetary values in DKK with thousand separators (e.g., kr 1,234,567)
- Use Snowflake brand colors (#29B5E8 blue, #1a1a2e dark)
- Add a "Last Refreshed" timestamp showing when Dynamic Tables last updated
```

### What to Look For

- Cortex Code generates a complete Streamlit app with `import streamlit as st`
- Queries use `session.sql()` to read from `DT_BRANCH_PERFORMANCE` and `DT_CUSTOMER_360`
- Sidebar filters dynamically adjust the queries
- The "Last Refreshed" timestamp queries Dynamic Table metadata via `INFORMATION_SCHEMA`
- All monetary values display in DKK format

### Deploying the Dashboard

Cortex Code will use the `$developing-with-streamlit` skill to create and deploy the app directly in Snowflake. Once deployed, the dashboard is accessible through Snowsight — no additional setup required.

---

## Task 4: Live Demo — Insert New Data

### Proving the Pipeline Works

This is the moment that sells the solution. You'll insert new transactions into the raw table and watch the entire pipeline — staging, mart, and dashboard — update automatically within minutes.

### Prompt — Copy and Paste into Cortex Code

```
Let's demonstrate the real-time pipeline. Insert 10 new transactions into NORDKREDIT_DEMO.RAW.TRANSACTIONS with today's date — a mix of large deposits and withdrawals in Copenhagen and Aarhus.

Then show me the refresh history for the Dynamic Tables to confirm they're picking up the new data. After the refresh completes, query DT_BRANCH_PERFORMANCE to show the updated numbers.
```

### What to Look For

- New rows appear in `RAW.TRANSACTIONS`
- `INFORMATION_SCHEMA.DYNAMIC_TABLE_REFRESH_HISTORY` shows refresh events triggered by the new data
- `DT_BRANCH_PERFORMANCE` reflects updated deposit/withdrawal totals for Copenhagen and Aarhus
- Refreshing the Streamlit dashboard shows the new numbers — no manual intervention

### Try This

After confirming the pipeline refreshed, go back to the Streamlit dashboard in Snowsight. Filter by Copenhagen or Aarhus. The new transactions should already be reflected in the KPI cards and charts.

---

## What You Built

| | Before | After |
|---|--------|-------|
| **Data Pipeline** | Manual ETL jobs run overnight, break frequently, require on-call engineers to fix | Declarative Dynamic Tables refresh automatically within minutes — no ETL code to maintain |
| **Branch Reporting** | Branch managers use Excel reports that are **2 weeks stale** | Interactive Streamlit dashboard shows **real-time data** with filters, charts, and drill-downs |
| **Maintenance** | ETL scripts, cron jobs, orchestration tools, error handling, retry logic | A `SELECT` statement and a `TARGET_LAG` — Snowflake handles the rest |
| **Time to Insight** | Days to weeks | Minutes |

---

## Key Concepts to Remember

- **Dynamic Tables** replace ETL pipelines with declarative SQL. Write what you want, not how to get it.
- **TARGET_LAG** controls freshness — tighter lag means more frequent refreshes (and more compute).
- **Automatic DAG** — Snowflake detects dependencies between Dynamic Tables and refreshes them in the correct order.
- **Streamlit in Snowflake** — Python dashboards that run inside Snowflake, querying data without moving it.
- **Together**, Dynamic Tables + Streamlit turn a stale-Excel-report problem into a live, self-maintaining analytics platform.

---

[← Exercise 3](exercise-3-cortex-analyst.md) | [Exercise 5 →](exercise-5-governance.md)
