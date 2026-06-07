# Lead Rescue Outreach Pack

A sell/test pack for Matt's AI Lead Rescue offer.

## What it is

A practical local Perth service offer built around the existing Customer Support Agent MVP:

```text
$299 AI Lead Rescue Audit
-> $900-$1,500 Lead Rescue Setup
-> $199/month care plan
```

## Built assets

- `index.html` — mobile landing page + outreach tracker
- `data/lead-rescue-20.csv` — 20 lead pilot CSV
- `data/lead-rescue-20.json` — dashboard data
- `outreach-scripts.md` — first messages and follow-ups
- `audit-checklist.md` — 10-point manual audit checklist
- `demo-script.md` — 5-minute demo script
- `build_leads.js` — extracts/scored leads from existing candidate CSV
- `test.js` — regression tests

## Run

```bash
cd ~/projects/_active/lead-rescue-outreach-pack
node test.js
node build_leads.js
python3 -m http.server 8853
```

Open:

```text
http://127.0.0.1:8853
```

## Important

The 20 leads are public-data candidates. They are not guaranteed no-website/no-problem leads.

Before contact:

1. Open Google Maps link.
2. Check if Google Business Profile has a real website button.
3. Check web search link.
4. If they have a good website/follow-up path, skip.
5. If weak/missing, send the outreach message.

## Current action

Verify 5 leads manually, then send 3 messages.

Do not add more features until at least 3 humans see the offer.
