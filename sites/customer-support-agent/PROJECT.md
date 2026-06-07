# Customer Support Agent MVP

## Bucket

Fast Cash / Main Business infrastructure

## Disposition

**A. Do Now** as a practical service tool. Secondary **D. SaaS** only after Matt uses it internally with real support messages.

## 1. What it is

A local-first customer support agent that takes a customer message, classifies the request, checks urgency, retrieves relevant service knowledge, drafts a reply, and creates a manual-review ticket. v0.1 is deliberately approval-gated: it helps Matt respond faster but does not auto-send or make commitments.

## 2. Who would pay for it

Best first customer is Matt himself through PerthTechCare / LeadRescue work. External paying customer later: tiny Perth service businesses that miss enquiries, have messy support inboxes, or need a cheap first-line response helper without buying Zendesk/Intercom.

## 3. How it could make money

- Internal leverage: faster replies = more closed local IT/lead-rescue jobs.
- Setup service: AUD $250-$750 to install/tune for a small business.
- Monthly care: AUD $49-$149/month for knowledge-base updates, inbox routing, reporting.
- SaaS later: AUD $19-$49/month if it becomes multi-tenant with email/chat integrations.

## 4. Fastest MVP version

The current v0.1:

- static browser app
- pure JS tested logic
- seeded knowledge base
- draft reply + ticket JSON
- no backend, no credentials, no auto-send

This proves whether the workflow is useful before building email/LLM integrations.

## 5. Tools needed

Current:

- HTML/CSS/JS
- Node for tests
- Python HTTP server for local preview

Later:

- SQLite or localStorage ticket history
- SMTP/IMAP only after credentials exist
- LLM API optional, but start rule-based to keep it cheap and controllable

## 6. First 3 actions

1. Test with 10 fake/real messages from PerthTechCare, LeadRescue, hydroponics support, and general IT support.
2. Add editable knowledge-base rows and ticket export.
3. Use the outputs to create a service offer: "I install a customer response assistant for small local businesses."

## 7. Risks or blockers

- Auto-send could damage reputation if it promises the wrong thing.
- Generic AI support agents are saturated; Matt's edge is practical setup for small technical/local businesses.
- Email integration needs proper credentials and spam-safe behaviour.
- Privacy: real customer messages need safe storage and clear data handling.

## 8. Fit with Matt

Strong fit. It combines Matt's practical IT/software skills, local service angle, AI automation interest, and existing PerthTechCare / LeadRescue direction. This is better than a generic "AI chatbot SaaS" because the first version is an internal tool that can immediately support a real service offer.

## Current verification

```text
node test.js
```

Expected result:

```text
All customer support agent tests passed.
```
