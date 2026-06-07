# AI Enabled Dev Shop - Build Plan

## Disposition
A - Do Now. Fast Cash primary, Main Business secondary.

## Research snapshot

Current market signal:
- AI automation services are being sold as project builds, retainers, and performance-based services.
- Common public pricing ranges found:
  - Basic automation: about $1,000-$2,500 project fee.
  - Setup fees: about $500-$10,000+ depending on integration complexity.
  - Monthly support/retainers: about $500/month low end, commonly $3,000-$10,000 for stronger agency packages.
  - Australian providers advertise automation strategy around $5,000, built-out projects around $15,000, ongoing management around $5,000/month.
- Best positioning is vertical/specific, not generic "AI for everyone".
- Strongest wedge for Matt: Perth local service businesses/tradies where one recovered job can pay for the setup.

Sources checked:
- Digital Agency Network: AI automation pricing models and typical cost ranges.
- Presta: AI automation service business model, vertical specialization, 60-80% margin claim, service-first advantage.
- Australian AI automation agency search results: local providers advertising $5k+ strategy / $15k builds.

## 1. What it is

A small AI-enabled dev shop that sells practical builds to Perth small businesses: simple high-converting websites, quote forms, lead follow-up automations, customer FAQ/chat assistants, admin dashboards, and internal tools. It should not be pitched as vague AI transformation. It should be pitched as "we recover missed leads, reduce admin, and ship useful software fast".

## 2. Who would pay

Primary customer:
- Perth solo/small service businesses with weak web presence and high-value jobs.

Best first niches:
- Mechanics / panel beaters / auto electricians.
- Electricians / plumbers / aircon / locksmiths.
- Repair shops.
- Landscapers / builders.

Why they pay:
- One extra booked job can be worth $300-$2,000+.
- A missed quote follow-up or weak website is easy to understand.
- They do not want a complex SaaS pitch; they want phone calls and quote requests.

## 3. How it makes money

Offer ladder:

1. AI Lead Site
- Price: $699-$899 AUD setup.
- Deliverable: one-page site, mobile CTA, quote form, Google Maps/reviews links, service copy, basic analytics.

2. AI Lead Rescue Audit
- Price: $299 AUD.
- Deliverable: 5-10 minute audit video/PDF showing missed lead points: website, Google Business Profile, response time, follow-up, quote CTA.

3. Lead Follow-Up Automation
- Price: $900-$1,500 AUD setup.
- Deliverable: form -> email/SMS notification -> Google Sheet/CRM row -> follow-up reminder -> quote status tracker.

4. Monthly Care
- Price: $150-$400 AUD/month.
- Deliverable: hosting support, small edits, analytics report, uptime/checks, monthly improvement.

5. Bigger MVP/Internal Tool
- Price: $3k-$8k+.
- Deliverable: internal dashboard, stock/job tracker, customer portal, AI assistant, database app.

## 4. Fastest MVP version

Do not build a full agency first.

MVP this week:
- One standalone landing page: already built as `single-file-hosting/ai-enabled-dev-shop.html`.
- One offer: "$699 AI Lead Site" or "$299 AI Lead Rescue Audit".
- One lead source: existing Perth tradie CSV.
- One proof asset: make a mockup for one real business from the shortlist.
- One test: contact 10 businesses and measure replies.

Success threshold:
- 10 messages/calls -> 1 reply = weak but alive.
- 20 messages/calls -> 2+ replies = continue.
- 20 messages/calls -> 0 replies = change niche or offer, not the tech stack.

## 5. Tools needed

Delivery tools:
- Static HTML/CSS for starter sites.
- Netlify, Vercel, GitHub Pages, or cheap cPanel hosting.
- Google Business Profile links/manual guidance.
- Formspree, Netlify Forms, Tally, Airtable, Google Sheets, or simple backend.
- n8n/Zapier/Make for automations where useful.
- OpenAI-compatible LLM endpoint for chatbot/copy/summary features.
- Optional local tooling: Ollama/Hermes/NullClaw style stack for demos, not client-critical systems yet.

Sales tools:
- Existing lead list: `/home/donnahs/projects/_active/perth-no-website-tradie-leads/data/priority_tradie_outreach.csv`
- Outreach plan: `/home/donnahs/projects/_active/perth-no-website-tradie-leads/reports/outreach_plan.md`
- Landing page: `/home/donnahs/projects/_active/four-business-websites/single-file-hosting/ai-enabled-dev-shop.html`

## 6. First 3 actions

1. Pick ONE offer for first test:
   - Recommended: $299 AI Lead Rescue Audit.
   - Reason: easier yes than $1,500 automation, and it creates a natural upsell.

2. Manually verify 10 leads from the Perth no-website shortlist:
   - Google Business Profile has no/weak website.
   - Business is open.
   - Clear phone/Facebook/contact path.
   - High-value service category.

3. Send this short message:

```text
Hey [Name], I am local in Perth. I was checking [service] businesses in [suburb] and noticed [Business] looks like it may be missing a proper quote page / follow-up path.

I build simple AI-enabled lead systems for small operators: website, quote form, instant alerts, and follow-up reminders.

I can do a quick $299 lead rescue audit showing exactly where jobs might be leaking before you spend on a full site.

Want me to send an example?
```

## 7. Risks or blockers

- Trust gap: "AI agency" sounds scammy. Use practical wording: websites, quote forms, follow-up, admin automation.
- No proof yet: build 1-2 mockups or mini audit examples before heavy outreach.
- Too broad: do not pitch every industry. Start with trades/repair because Matt understands practical businesses.
- Fulfilment creep: clients will ask for everything. Keep fixed-scope packages.
- Support burden: monthly care must have clear limits.
- Client data/privacy: avoid handling sensitive client data until proper agreements and secure hosting are in place.

## 8. Fit check

Strong fit for Matt.

Why:
- Uses software, web, automation, electronics/repair understanding, and local Perth context.
- Can produce cash faster than SaaS.
- Can become a pipeline into bigger SaaS/tools later.
- Reuses the tradie lead engine already built.

Weakness:
- Requires direct outreach/sales. The build skill is there; the uncomfortable part is contacting real businesses.

## Positioning

Bad positioning:
- "AI automation agency"
- "We transform your business with AI"
- "ChatGPT for your business"

Good positioning:
- "Recover missed leads from your website and quote process."
- "Simple quote page + instant follow-up system for Perth tradies."
- "No agency fluff. One useful system installed fast."

## Recommended launch package

Name: Perth Lead Rescue System

Includes:
- One-page site or quote page.
- Click-to-call and quote CTA.
- Form sends instant email/SMS.
- Lead saved to Google Sheet/Airtable.
- Follow-up reminder after 24 hours.
- Basic AI-assisted FAQ/copy block.
- Monthly care option.

Pricing:
- Audit: $299 AUD.
- Setup: $999 AUD.
- Care: $199/month.

## This week's shipping target

By Sunday:
- Host `ai-enabled-dev-shop.html` somewhere public.
- Create one example mockup for a real local service business.
- Verify 10 leads.
- Send 10 personalised outreach messages.
- Track replies in CSV.

Do not build a bigger platform until a real person replies.
