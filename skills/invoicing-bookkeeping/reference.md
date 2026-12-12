# Invoicing and bookkeeping: reference

Companion to [SKILL.md](SKILL.md). Templates, decision trees, mappings, formulas and benchmarks.

## 1. Fix-an-invoice decision tree (every action needs the user's yes)

```
Invoice wrong?
  status DRAFT
     -> update the draft with the FULL corrected line list; re-verify the total
  status OPEN (sent, unpaid)
     whole invoice wrong, or wrong client     -> propose void + new draft
     part of the amount wrong, or a discount  -> propose a credit note (keeps the original on record)
  status PAID
     overbilled                               -> propose credit note + refund, or credit balance for next invoice
     underbilled                              -> propose a new invoice for the difference, referencing the original
Payment received outside the invoicing tool (check, bank transfer, wire)
     -> confirm the deposit in the bank first, then propose "mark paid" with the deposit as evidence
```

Notes:
- A credit note on an open invoice reduces what is owed; credited down to zero, the invoice counts as settled (Stripe, QuickBooks and Xero behave this way).
- Voiding keeps the invoice number in the sequence; do not delete sent invoices.
- Refunds move money: always the user's call.

## 2. Follow-up email templates (drafts in the user's voice, never sent by you)

Follow-up #1 (8-14 days late):
```
Subject: Re: Invoice <number> - <client>

Hi <first name>,

Quick check on invoice <number> for <currency> <amount>, due <date>.
Pay link: <link>

Is anything on your side holding it up (PO number, approver, details)? Happy to fix it.

Thanks,
<user's name>
```

Follow-up #2 (15-30 days late): restate amount, due date and link; ask for an expected payment date; offer a 10-minute call to sort out anything blocking.

Follow-up #3 (31-60 days late): note the invoice is now more than 30 days past due; ask for payment by a specific date; mention next steps only as the user decides (pause of new work, payment plan).

Rules: no late fees or interest unless the agreement includes them and the user approves. Keep the thread. One draft per thread. Match the user's usual tone from past emails to this client.

## 3. Processor to ledger mapping (clearing-account pattern)

| Processor event | Ledger entry |
|---|---|
| Charge or invoice paid | Dr Processor clearing / Cr Revenue (gross), plus Cr Sales tax payable if tax was charged |
| Processor fee | Dr Merchant fees / Cr Processor clearing |
| Refund | Dr Revenue (or Refunds contra-revenue) / Cr Processor clearing |
| Payout to bank | Dr Bank / Cr Processor clearing (a transfer, not income) |
| Dispute or chargeback, plus dispute fee | Dr Revenue or Disputes, Dr Merchant fees / Cr Processor clearing |
| Dispute won | Reverse the dispute entry |
| Reserve held or released | Dr/Cr Processor reserve (asset) / Processor clearing |

Month-end check: clearing account balance = processor balance on its balance report. If the books instead record net payouts with a fee split per deposit, keep that pattern; consistency beats switching mid-year.

## 4. Multi-currency notes

- Each currency balance (bank or wallet) is usually its own ledger account. Reconcile each to its own statement in that currency.
- Conversions between the business's own currency balances are transfers. The FX gain or loss is the difference between the rate booked and the rate realized. List it; do not plug.
- Revalue foreign-currency balances at month end only if the accountant's policy says so.
- Never initiate a conversion or transfer.

## 5. Ledger connector cautions

- Some accounting APIs return HTTP 200 on a failed write with an error inside the body (a success flag or an input-errors list). Check the body, not just the status.
- Retrying a failed create can duplicate entries when the API has no idempotency key. After any error, re-read before retrying.
- Many accounting APIs are rate limited (tens of requests per minute is common). Batch reads; avoid per-row loops.
- Some public APIs can create transactions but not edit, merge or delete them. Check what the connector supports before planning a write workflow; if it cannot do the fix, hand the user a precise list to apply in the web app.
- Connector down or refusing credentials: report blocked and ask the user to reconnect. Do not work around it by scraping or bulk CSV import without asking.

## 6. Duplicate detection details

Candidate pair: same account, same absolute amount, dates within 2 days, and similar description. Strengthen with:
- Same reference or check number: near-certain duplicate.
- One side manual, one side imported: usually duplicate.
- Recurring vendor with identical monthly amounts: not a duplicate if a month apart. Look at the period.
- Two identical card charges on the same day can be real (two purchases). Ask for the receipt before merging.

## 7. Formulas

- **DSO** = (ending AR / credit sales in the period) x days in the period.
- **CEI** (collection effectiveness index) = (beginning AR + credit sales - ending total AR) / (beginning AR + credit sales - ending current AR) x 100. Near 100% is very effective. CEI ignores how old the balances are; read it with the aging report.
- **Billing error rate** = invoices voided or credited because of an error / invoices sent.
- **Close time** = business days from month end to close pack delivered.
- **Flux flag** = abs(this month - comparison) / comparison > 20% AND abs(difference) > materiality amount.

## 8. Benchmarks (for context, cite the source when you use them)

| Metric | Value | Source |
|---|---|---|
| US small businesses owed money on unpaid invoices | 56%, average about $17.5K owed | Intuit QuickBooks Small Business Late Payments Report 2025 (US survey, n=2,487, Jan 2025) |
| US small businesses with invoices over 30 days overdue | 47% | same |
| Average days paid late, small business | about 8 days in the US and UK, about 10 in Canada | Xero Small Business Insights, Dec 2025 quarter |
| Share of B2B credit sales overdue (Canada) | 44% | Atradius Payment Practices Barometer, Canada, Sep 2025 |
| Finance teams needing 6+ business days to close | about half; under 1 in 5 close in 1-3 days | Ledge month-end close benchmarks 2025 (small sample, about 100 teams) |
| Median close time | about 6 calendar days | APQC, as cited by secondary sources |

Treat vendor marketing claims (for example "most invoices paid within 24 hours") as unverified and keep them out of client-facing text.

## 9. Records to keep for each run

- Before and after state for every ledger change you made, with date and link.
- The source document behind every invoice line (agreement clause, call note, timesheet).
- The list of items you blocked for the period lock, and why.
- The close pack per month.
