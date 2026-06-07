# Customer Support Agent MVP

Local-first customer support drafting agent for Matt's business/service lanes.

## What it does

- Classifies customer intent: pricing, booking, technical support, complaint, general question.
- Scores urgency: low / medium / high.
- Retrieves relevant knowledge-base entries.
- Drafts a support reply.
- Creates a ticket JSON object for manual review.
- Runs fully in the browser for v0.1. No API keys, no auto-send, no account risk.

## Run

```bash
cd ~/projects/_active/customer-support-agent-mvp
node test.js
python3 -m http.server 8845
```

Open:

```text
http://127.0.0.1:8845
```

## Files

```text
support_agent.logic.js  # pure tested agent logic
app.js                  # browser UI wiring
index.html              # mobile-friendly dashboard
style.css               # dark responsive UI
test.js                 # node assertions
PROJECT.md              # project/evaluation notes
```

## Safety rule

This MVP is approval-gated. It drafts replies and tickets; it does not automatically send emails, DMs, quotes, refunds, bookings, or promises.

## Next useful build

Turn this into a PerthTechCare / LeadRescue module:

1. Add editable knowledge-base rows in localStorage.
2. Add ticket history/export CSV.
3. Add email intake later only after Yahoo app password / SMTP credentials exist.
