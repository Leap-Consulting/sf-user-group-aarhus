# Exercise 2: Self-Service Analytics with Semantic Views

> **Scenario:** NordKredit Bank's Head of Data has a recurring problem — business users in Risk, Finance, and Retail Banking submit ad-hoc data requests that take the SQL team days to fulfil. By the time the answer arrives, the meeting is over and the decision has been made on gut feeling. In this exercise you will eliminate that bottleneck by building a Semantic View that lets anyone ask questions in plain Danish or English and get answers in seconds.

---

## Background: What Is a Semantic View?

A **Semantic View** is a metadata layer you create on top of your Snowflake tables. It tells Cortex Analyst:

- Which columns are **dimensions** (things you group or filter by) and which are **measures** (things you count or sum).
- What each column **means** in business terms — so the AI generates correct SQL even when column names are cryptic.
- **Synonyms** — alternative words users might type. This is critical for NordKredit because analysts may ask questions in Danish ("Hvad er vores indlån i København?") or use internal jargon.

Once a Semantic View exists, any authorised user can query it through Cortex Analyst without writing a single line of SQL.

---

## Task 1: Create the Semantic View

### Why This Matters for NordKredit

NordKredit's `NORDKREDIT_DEMO.RAW` schema contains transactional and customer data, but the column names and table relationships are not self-documenting. A Semantic View bridges the gap between raw data and business language. After this task, Cortex Analyst will understand what "NPL ratio" means, how to calculate total deposits, and that "realkreditlån" is the Danish word for mortgage.

### Instructions

Copy the prompt below into Cortex Code and run it:

```
Using the $semantic-view skill, create a semantic view called NORDKREDIT_DEMO.ANALYTICS.SV_BANKING_ANALYTICS over the tables in NORDKREDIT_DEMO.RAW.

Include these dimensions:
- Customer segment (Retail, Premium, Private Banking)
- City (Copenhagen, Aarhus, Odense, Aalborg)
- Account type (Savings, Checking, Mortgage, Investment)
- Transaction type (Deposit, Withdrawal, Transfer, Bill Payment, Card Purchase)
- Loan status (Current, NPL, Paid Off)
- Time dimensions (month, quarter, year)

Include these measures:
- Total deposits (sum of deposit transactions)
- Total withdrawals (sum of withdrawal transactions)
- Average account balance
- Number of active customers
- NPL ratio (non-performing loans / total loans)
- Total loan outstanding balance
- Transaction count
- Average transaction amount

Add synonyms for Danish banking terminology:
- "privatkunde" = Retail segment
- "premium kunde" = Premium segment
- "private banking" = Private Banking segment
- "indlån" = deposits
- "udlån" = loans
- "overtræk" = overdraft
- "realkreditlån" = mortgage

Add descriptions to help Cortex Analyst understand each metric's business meaning.
```

### Expected Outcome

Cortex Code will:

1. Inspect the tables in `NORDKREDIT_DEMO.RAW` to discover columns and data types.
2. Generate a `CREATE SEMANTIC VIEW` DDL that maps raw columns to business-friendly dimensions, measures, synonyms, and descriptions.
3. Execute the DDL to create `NORDKREDIT_DEMO.ANALYTICS.SV_BANKING_ANALYTICS`.

You should see a confirmation that the semantic view was created. You can verify it exists by running:

```sql
SHOW SEMANTIC VIEWS IN SCHEMA NORDKREDIT_DEMO.ANALYTICS;
```

---

## Task 2: Test with Natural Language Queries

### Why This Matters

The whole point of a Semantic View is to let business users ask questions in their own words. In this task you will simulate four progressively complex questions — the kind that NordKredit's Risk team, Finance team, and branch managers ask every week.

### Instructions

Run each prompt below one at a time. After each answer, review the generated SQL and the result to confirm it makes sense.

**Query 1 — Simple aggregation (segment breakdown):**

```
Using Cortex Analyst, ask the semantic view NORDKREDIT_DEMO.ANALYTICS.SV_BANKING_ANALYTICS: "How many active customers does NordKredit have in each segment?"
```

**Query 2 — Ranked results with a filter (top cities by deposits):**

```
Ask the semantic view: "What is the total deposit balance by city? Show me the top 3 cities."
```

**Query 3 — Ratio comparison across loan types (risk analysis):**

```
Ask the semantic view: "What is the NPL ratio for mortgage loans compared to personal loans?"
```

**Query 4 — Period-over-period comparison (trend analysis):**

```
Ask the semantic view: "Compare total transaction volume this quarter versus last quarter, broken down by transaction type."
```

### Expected Outcome

For each query, Cortex Analyst will:

1. Interpret the natural-language question against the Semantic View metadata.
2. Generate and execute the corresponding SQL.
3. Return a result set that directly answers the question.

Pay attention to whether:

- The correct measures and dimensions are used.
- Filters (e.g., top 3, mortgage vs. personal) are applied accurately.
- Time logic (this quarter vs. last quarter) is handled correctly.

If something looks wrong, that is expected — it leads directly into Task 3.

---

## Task 3: Iterate and Improve the Semantic View

### Why This Matters

A Semantic View is not a one-and-done artefact. As you test queries, you will discover gaps — missing synonyms, ambiguous metric definitions, or measures that the model cannot resolve. Iterating on the Semantic View is how you move from "mostly works" to "production-ready self-service analytics."

### Instructions

Copy the prompt below into Cortex Code:

```
Review the semantic view NORDKREDIT_DEMO.ANALYTICS.SV_BANKING_ANALYTICS. Are there any missing synonyms or metrics that would help business users ask questions about customer profitability, loan risk, or transaction trends? Suggest improvements and apply them.
```

### Expected Outcome

Cortex Code will:

1. Read the current Semantic View definition.
2. Identify gaps — for example:
   - Missing synonyms (e.g., "kundesegment" for customer segment, "betalinger" for payments).
   - Missing measures (e.g., average revenue per customer, loan-to-deposit ratio).
   - Ambiguous descriptions that could cause incorrect SQL generation.
3. Propose specific additions or changes.
4. Apply the improvements with an `ALTER SEMANTIC VIEW` or a recreate.

Review the suggestions carefully. If you disagree with any, tell Cortex Code to skip them — the goal is a Semantic View that reflects how NordKredit's teams actually talk about their data.

---

## What You Built

| | Before | After |
|---|---|---|
| **Who can query data** | Only the SQL team | Any business user with Snowflake access |
| **Time to answer** | Days (submit ticket, wait in queue) | Seconds (ask in plain language) |
| **Language support** | SQL only | Danish and English natural language |
| **Risk of misinterpretation** | High (ad-hoc SQL without context) | Low (measures and logic defined centrally in the Semantic View) |
| **Iteration speed** | Slow (rewrite SQL each time) | Fast (refine the Semantic View once, all queries improve) |

NordKredit's Head of Data can now point business users to Cortex Analyst and say: *"Just ask your question."* The SQL team is freed up for engineering work instead of fielding repetitive ad-hoc requests.

---

**Next:** [Exercise 3 →](exercise-3-cortex-agent.md) — Build a Cortex Agent that combines the Semantic View with unstructured documents (board reports, policy PDFs) for a unified conversational analytics experience.
