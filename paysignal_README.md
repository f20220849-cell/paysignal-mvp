# PaySignal: Receivables Intelligence for Cross-Border Payments

**PM Portfolio Project by Aditya Bayar | April 2026**

## What It Does

PaySignal is an intelligence layer that sits on top of a cross-border payments platform and solves the most anxious moment in an Indian freelancer or SMB's financial life: the silence between sending an invoice and watching money arrive.

### Core Features

- **Invoice Read Receipts** — Know the exact moment your client opened your invoice
- **Client Pay Score** — A 1 to 5 reliability score per client based on their payment history
- **Risk Classification** — Every outstanding invoice classified as Low, Medium, or High risk, updated daily
- **AI Follow-up Drafts** — Contextual follow-up messages generated at the optimal timing with the right tone
- **Cash Flow Forecast** — 30-day INR inflow projection based on payment behavior and risk scores
- **Client Profiles** — Full payment history per client including on-time rate and average payment days

### Three Demo Profiles

- **Riya Kapoor** — UX Designer, 8 to 12 invoices per month
- **Sanjeev Mehrotra** — Agency Principal, 20 to 35 invoices per month
- **Prachi Joshi** — SaaS Founder, 5 to 8 large invoices per month

## The Problem It Solves

81% of Indian freelancers send a WhatsApp to confirm invoice receipt within 24 hours of sending. Users lose 3.2 hours per week to manual follow-up. Without payment intelligence, follow-ups come too early, damage client relationships, and miss the optimal collection window. PaySignal eliminates all of this.

## Run Locally

```bash
pip install streamlit
streamlit run app.py
```

## Deploy on Streamlit Cloud

1. Push to GitHub
2. Go to share.streamlit.io
3. Connect repo, set main file to app.py, deploy

## Technology

Pure Python with Streamlit. No API keys. No external dependencies. All intelligence runs locally using a financial scoring engine built from scratch.
