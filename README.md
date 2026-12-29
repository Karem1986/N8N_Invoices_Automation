# Invoice Processor

Saves small business owners from typing supplier invoices into a spreadsheet and warns them when a payment is due within 7 days.

Built with n8n (self-hosted in Docker), Claude and Python.

![The workflow in n8n](Invoice_MVP_02.png)

## How it works

```
Gmail → PDF text → has text? → Claude extracts fields → is it an invoice? → Python validation
      → duplicate check → Google Sheets row → email alert if action is needed
```

| PDF that arrives | What happens |
|---|---|
| New invoice | Row in the sheet, plus an alert if it needs attention |
| Duplicate invoice | Stopped, no second row |
| Not an invoice | Labelled "Geen factuur" (not an invoice) |
| No readable text, such as a scan | Labelled "Handmatig nakijken" (check manually) |

An invoice needs attention when it is due within 7 days, overdue, over 1,000, or fails validation.

## Design decisions

- **The AI reads, code checks.** Claude handles layouts that differ per supplier. Python then checks that subtotal + VAT equals the total and that dates are valid.
- **Unreadable files go to a person.** An image-only PDF once stopped the whole run. It is now detected before the AI step.
- **One alert per run.** An accidental loop once sent about 200 emails. A run-index guard now prevents that.

## Results so far

Tested on three fictional invoices: a clean Dutch one, a messy Dutch one with two VAT rates, and a UK one in GBP. All fields were extracted correctly, in about 7 seconds and for less than one cent per invoice.

Three invoices is an initial MVP test. A larger test set is the next step.

We need both tests: pydantic and pytests. One checks the correct type whereas pytests check the correct values because AI can read wrong.

## Run it yourself

1. Copy `.env.example` to `.env` and set `RUNNERS_TOKEN` to a long random value.
2. Create the volume and start n8n:

   ```
   docker volume create n8n
   docker compose up -d
   ```

3. Open http://localhost:5678 and import `workflow/invoice-processor.json`.
4. Add your own Gmail, Google Sheets and Anthropic credentials.
5. Set your invoice address, alert address, sheet and Gmail labels in the nodes, then publish.
6. Email yourself a PDF from `sample-invoices/`.

## Known limitations

- If the Gmail login expires, no run starts, so no error alert is sent.
- If writing to the sheet fails, retry the failed run: a resent invoice counts as a duplicate.

## Next

- A test set of 20 to 30 invoices with accuracy per field
- A Python service with LangGraph for retries, scanned PDFs and human review
