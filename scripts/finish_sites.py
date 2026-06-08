#!/usr/bin/env python3
from pathlib import Path

root = Path(__file__).resolve().parents[1]
email = 'Mattdonnelly@yahoo.com.au'
phone = '0487 589 629'

BASE_CSS = """
    :root{--bg:#071018;--panel:#101b2a;--panel2:#14243a;--text:#f5f7fb;--muted:#a8b3c7;--line:rgba(255,255,255,.12);--accent:#46f0a8;--accent2:#6ee7ff;--max:1120px}
    *{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:radial-gradient(circle at top left,rgba(70,240,168,.14),transparent 34%),var(--bg);color:var(--text);font-family:Inter,ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif;line-height:1.55}a{color:inherit}.wrap{width:min(var(--max),calc(100% - 28px));margin:auto}.top{position:sticky;top:0;z-index:10;background:rgba(7,16,24,.86);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}nav{min-height:66px;display:flex;align-items:center;justify-content:space-between;gap:14px}.brand{font-weight:950;letter-spacing:-.04em;text-decoration:none}.links{display:flex;gap:14px;flex-wrap:wrap}.links a{color:var(--muted);text-decoration:none;font-weight:800;font-size:14px}.links a:hover{color:var(--text)}.hero{padding:70px 0 34px;display:grid;grid-template-columns:1.08fr .92fr;gap:22px;align-items:center}.kicker{display:inline-flex;gap:8px;align-items:center;border:1px solid var(--line);border-radius:999px;padding:7px 10px;color:var(--accent);font-size:12px;text-transform:uppercase;letter-spacing:.12em;font-weight:950}.kicker:before{content:'';width:8px;height:8px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 5px rgba(70,240,168,.12)}h1{font-size:clamp(38px,7vw,76px);line-height:.96;letter-spacing:-.07em;margin:18px 0}h2{font-size:clamp(28px,4vw,48px);line-height:1;letter-spacing:-.05em;margin:0 0 12px}h3{letter-spacing:-.03em}p{color:var(--muted);max-width:760px}.lead{font-size:clamp(17px,2vw,21px)}.actions{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}.btn{display:inline-flex;align-items:center;justify-content:center;border-radius:999px;padding:13px 18px;background:var(--accent);color:#06120c;text-decoration:none;font-weight:950;box-shadow:0 18px 60px rgba(70,240,168,.18)}.btn.secondary{background:var(--panel2);color:var(--text);box-shadow:0 0 0 1px var(--line)}.panel,.card{background:linear-gradient(135deg,rgba(16,27,42,.96),rgba(10,20,33,.96));border:1px solid var(--line);border-radius:22px;padding:22px;box-shadow:0 22px 70px rgba(0,0,0,.24)}.section{padding:42px 0}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.grid.two{grid-template-columns:repeat(2,1fr)}.card{min-height:210px}.card b,.price{color:var(--accent);font-size:26px;display:block;margin-bottom:8px}.list{display:grid;gap:10px;margin:0;padding:0;list-style:none}.list li{background:rgba(255,255,255,.04);border:1px solid var(--line);border-radius:14px;padding:12px;color:var(--muted)}.proof{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:18px}.proof div{border:1px solid var(--line);border-radius:16px;padding:14px;background:rgba(255,255,255,.04)}.proof strong{display:block;font-size:24px;color:var(--text)}.cta{margin:48px 0;padding:28px;border-radius:26px;background:linear-gradient(135deg,rgba(70,240,168,.2),rgba(110,231,255,.12));border:1px solid rgba(70,240,168,.35)}footer{border-top:1px solid var(--line);padding:28px 0;color:var(--muted);font-size:14px}.mock{min-height:340px;display:grid;gap:12px}.bar{height:14px;border-radius:999px;background:rgba(255,255,255,.16)}.block{border-radius:18px;background:rgba(255,255,255,.07);border:1px solid var(--line)}@media(max-width:860px){.hero,.grid,.grid.two,.proof{grid-template-columns:1fr}.links{display:none}.hero{padding-top:42px}.card{min-height:auto}}
"""

def page(title, desc, kicker, h1, lead, primary_label, primary_subject, secondary_label, sections):
    return f'''<!doctype html>
<html lang="en-AU">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <style>{BASE_CSS}</style>
</head>
<body>
  <header class="top"><nav class="wrap"><a class="brand" href="../hub/">← NOVA Websites</a><div class="links"><a href="#offer">Offer</a><a href="#proof">Proof</a><a href="#contact">Contact</a></div></nav></header>
  <main>
    <section class="hero wrap">
      <div><span class="kicker">{kicker}</span><h1>{h1}</h1><p class="lead">{lead}</p><div class="actions"><a class="btn" href="mailto:{email}?subject={primary_subject}">{primary_label}</a><a class="btn secondary" href="#offer">{secondary_label}</a></div></div>
      <aside class="panel mock" aria-label="Launch preview"><div class="bar" style="width:44%"></div><div class="block" style="height:92px"></div><div class="grid two"><div class="block" style="height:98px"></div><div class="block" style="height:98px"></div></div><div class="bar" style="width:72%"></div><div class="bar" style="width:58%"></div></aside>
    </section>
    {sections}
    <section class="wrap cta" id="contact"><h2>Ship it small. Prove it with one real customer.</h2><p>Built by Matt + NOVA as a lean Perth-first launch asset. For paid work, start with a fixed-scope setup, demo, or audit — no bloated agency package.</p><div class="actions"><a class="btn" href="mailto:{email}?subject={primary_subject}">Email Matt</a><a class="btn secondary" href="tel:+61487589629">Call {phone}</a></div></section>
  </main>
  <footer><div class="wrap">Matt Donnelly · Perth WA · {email} · {phone}</div></footer>
</body>
</html>
'''

perth_it = '''<section class="section wrap" id="offer"><h2>Practical IT help that makes the phone ring and the day run smoother.</h2><div class="grid">
<article class="card"><b>$99</b><h3>Tech Check</h3><p>Remote or local review of website, email, Google Business, backups, devices, printer/network pain, and obvious lead leaks.</p></article>
<article class="card"><b>$499+</b><h3>Starter Website Fix</h3><p>One-page site refresh with service blocks, click-to-call, quote CTA, Google map/review link, and practical copy.</p></article>
<article class="card"><b>$299+</b><h3>Workflow Cleanup</h3><p>Forms, enquiry tracking, follow-up templates, spreadsheet cleanup, and AI-drafted replies with manual approval.</p></article>
</div></section><section class="section wrap" id="proof"><div class="proof"><div><strong>Perth</strong><span>local-first</span></div><div><strong>Fixed</strong><span>scope jobs</span></div><div><strong>No</strong><span>agency fluff</span></div><div><strong>Fast</strong><span>handover notes</span></div></div></section><section class="section wrap"><h2>Best first customers</h2><ul class="list"><li>Tradies with no website or weak quote form.</li><li>Solo operators losing leads in SMS, email, Facebook, or missed calls.</li><li>Small offices with printer, Wi‑Fi, email, backup, or Microsoft 365 pain.</li><li>Local shops that need a simple landing page and review link.</li></ul></section>'''

tcg = '''<section class="section wrap" id="offer"><h2>TCG improvement content that can become ForgeTable products.</h2><div class="grid">
<article class="card"><b>01</b><h3>Practice logs</h3><p>Short match review templates: prize mapping, sequencing mistakes, matchup notes, and next-session drills.</p></article>
<article class="card"><b>02</b><h3>Deck consistency tools</h3><p>Checklists for opening hands, setup odds, comeback routes, and card-count discipline.</p></article>
<article class="card"><b>03</b><h3>Gear + digital products</h3><p>Bridge the blog into ForgeTable logbooks, printable score sheets, deck boxes, counters, and training dashboards.</p></article>
</div></section><section class="section wrap" id="proof"><h2>Starter article queue</h2><ul class="list"><li>How to review 5 games without lying to yourself.</li><li>The 10-card consistency check before a local event.</li><li>Prize mapping for newer competitive players.</li><li>What to write down after every loss.</li></ul></section>'''

cyber = '''<section class="section wrap" id="offer"><h2>Small-business cyber basics written for action, not fear.</h2><div class="grid">
<article class="card"><b>01</b><h3>Password + MFA cleanup</h3><p>Practical account hardening for email, banking, domains, social media, and admin systems.</p></article>
<article class="card"><b>02</b><h3>Backup sanity checks</h3><p>Make sure backups exist, restore, and are not all connected to the same ransomware blast radius.</p></article>
<article class="card"><b>03</b><h3>Phishing response</h3><p>Plain-English steps for suspicious emails, fake invoices, compromised accounts, and staff mistakes.</p></article>
</div></section><section class="section wrap" id="proof"><h2>Starter article queue</h2><ul class="list"><li>The 30-minute security check for Perth sole traders.</li><li>What to do when a staff email account gets phished.</li><li>Backups: the boring thing that saves the business.</li><li>Domain and website ownership checklist.</li></ul></section>'''

game = '''<section class="section wrap" id="offer"><h2>Game design notes that turn prototypes into useful assets.</h2><div class="grid">
<article class="card"><b>01</b><h3>Prototype breakdowns</h3><p>Small playable loops, what was tested, what failed, and what gets cut before scope explodes.</p></article>
<article class="card"><b>02</b><h3>Maker-friendly tools</h3><p>Card-game helpers, RPG starters, VR tabletop experiments, and browser-first demos that double as portfolio proof.</p></article>
<article class="card"><b>03</b><h3>ForgeTable bridge</h3><p>Use game-dev thinking to create TCG training tools, printable products, match logs, and local-first apps.</p></article>
</div></section><section class="section wrap" id="proof"><h2>Starter article queue</h2><ul class="list"><li>How to design a tiny TCG-like battle loop.</li><li>Why most solo game projects die from scope.</li><li>Browser prototypes before engines: when it works.</li><li>Turning a fun prototype into a sellable tool.</li></ul></section>'''

writes = {
'sites/perth-it-business/index.html': page('Perth IT Business Help | Websites, Devices, Automation', 'Practical Perth IT support, starter websites, Google Business cleanup, device troubleshooting, and small-business automation from Matt Donnelly.', 'Perth local fast-cash offer', 'Websites, devices, forms and follow-up systems for Perth small businesses.', 'A simple service page for local operators who need useful tech help without a giant agency engagement.', 'Book a $99 tech check', 'Perth IT tech check', 'View offer', perth_it),
'sites/pokemon-tcg-blog/index.html': page('ForgeTable TCG Improvement Notes | Practice Better', 'Pokemon TCG improvement notes, match review habits, deck consistency checklists, and ForgeTable digital product ideas.', 'ForgeTable content lane', 'Practice better, review cleaner, and turn TCG habits into products.', 'A launch-ready content hub for Pokemon TCG improvement articles, logbooks, match review templates, and future ForgeTable tools.', 'Ask about ForgeTable', 'ForgeTable TCG tools', 'View article queue', tcg),
'sites/cyber-security-blog/index.html': page('Practical Cyber Basics for Small Business | Matt Donnelly', 'Plain-English cyber security basics for small businesses: MFA, backups, phishing response, domain ownership, and simple security hygiene.', 'Small business cyber basics', 'Cyber security advice that a small business can actually follow.', 'A Perth-friendly content site for practical security checklists, account recovery, backup sanity checks, and phishing response basics.', 'Request a cyber check', 'Small business cyber check', 'View checks', cyber),
'sites/game-design/index.html': page('GameDev Forge Notes | Solo Prototypes and TCG Tools', 'Game design notes, browser prototypes, VR tabletop experiments, and solo-builder product thinking from Matt Donnelly and NOVA.', 'Fun to product pipeline', 'Game design notes that feed real tools, products, and portfolio proof.', 'A focused site for solo prototypes, tabletop/card-game ideas, browser demos, and practical lessons that can become ForgeTable or MakerTech products.', 'Discuss a prototype', 'GameDev Forge prototype', 'View ideas', game),
}
for rel, content in writes.items():
    (root / rel).write_text(content, encoding='utf-8')

# Customer Support Agent: preserve app, add navigation + sellable package section.
csa_path = root / 'sites/customer-support-agent/index.html'
csa = csa_path.read_text(encoding='utf-8')
csa = csa.replace('<title>Customer Support Agent MVP</title>', '<title>Customer Support Agent Setup | AI Draft Replies With Manual Approval</title>')
if 'mini-nav' not in csa:
    csa = csa.replace('<body>\n  <main class="app">', '<body>\n  <main class="app">\n    <nav class="mini-nav"><a href="../hub/">← NOVA Websites</a><a href="#offer">Setup offer</a><a href="mailto:Mattdonnelly@yahoo.com.au?subject=Customer%20Support%20Agent%20Setup">Contact</a></nav>')
csa = csa.replace('<p class="eyebrow">NOVA / Matt internal tool</p>\n      <h1>Customer Support Agent MVP</h1>\n      <p>Paste a customer message. The agent classifies intent, scores urgency, retrieves relevant knowledge, drafts a reply, and creates a manual-review ticket.</p>', '<p class="eyebrow">Fast-cash support automation demo</p>\n      <h1>Customer Support Agent Setup</h1>\n      <p>Paste a customer message. The agent classifies intent, scores urgency, retrieves relevant knowledge, drafts a reply, and creates a manual-review ticket. This is the demo version of a $150-$299 small-business setup offer.</p>\n      <div class="offer-strip"><strong>$150-$299 setup</strong><span>FAQ capture · reply templates · manual approval · simple ticket tracker</span><a href="mailto:Mattdonnelly@yahoo.com.au?subject=Customer%20Support%20Agent%20Setup">Ask Matt to set this up</a></div>')
if 'Sellable setup package' not in csa:
    csa = csa.replace('    <section class="results">', '''    <section class="panel" id="offer">
      <p class="eyebrow">Sellable setup package</p>
      <h2>What a client gets</h2>
      <div class="sales-grid">
        <article><strong>1. Support knowledge capture</strong><span>Turn FAQs, policies, prices and service notes into safe draft replies.</span></article>
        <article><strong>2. Manual-review workflow</strong><span>No risky auto-send. The owner approves, edits, then sends.</span></article>
        <article><strong>3. Lead + complaint triage</strong><span>Flags urgent jobs, refund requests, booking questions, and confused customers.</span></article>
      </div>
    </section>

    <section class="results">''')
csa_path.write_text(csa, encoding='utf-8')

css_path = root / 'sites/customer-support-agent/style.css'
css = css_path.read_text(encoding='utf-8')
if '.mini-nav' not in css:
    css += '''
.mini-nav { display:flex; justify-content:space-between; gap:12px; flex-wrap:wrap; margin:0 0 16px; }
.mini-nav a { color:var(--muted); text-decoration:none; font-weight:900; }
.offer-strip { display:flex; flex-wrap:wrap; gap:12px; align-items:center; margin-top:18px; padding:14px; border:1px solid rgba(70,240,168,.32); border-radius:18px; background:rgba(70,240,168,.10); }
.offer-strip strong { color:var(--accent); font-size:1.1rem; }
.offer-strip span { color:var(--muted); }
.offer-strip a { margin-left:auto; color:#04120c; background:var(--accent); padding:10px 12px; border-radius:999px; text-decoration:none; font-weight:950; }
.sales-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:12px; }
.sales-grid article { border:1px solid var(--line); background:rgba(255,255,255,.04); border-radius:16px; padding:14px; }
.sales-grid strong { display:block; color:var(--text); margin-bottom:8px; }
.sales-grid span { color:var(--muted); }
@media (max-width: 760px) { .sales-grid { grid-template-columns:1fr; } .offer-strip a { width:100%; text-align:center; } }
'''
css_path.write_text(css, encoding='utf-8')

# AI Enabled Dev Shop: add client-facing sprint offer without replacing the tool.
ai_path = root / 'sites/ai-enabled-dev-shop/index.html'
ai = ai_path.read_text(encoding='utf-8')
if 'Client-ready build sprint offer' not in ai:
    ai = ai.replace('</section>', '''</section>
    <section class="wrap panel" id="client-offer" style="margin:18px auto 30px">
      <p class="pill"><span class="dot"></span>Client-ready build sprint offer</p>
      <h2 class="section-title">Use this system to sell fixed-scope software builds.</h2>
      <p class="lead">Package the NOVA Dev Shop OS as a practical $499-$1,500 build sprint: landing page, support agent, lead tracker, simple dashboard, or automation workflow. Small scope, demo first, handover notes included.</p>
      <div class="actions"><a class="btn" href="mailto:Mattdonnelly@yahoo.com.au?subject=AI%20Enabled%20Dev%20Shop%20Build%20Sprint">Ask about a build sprint</a><a class="btn ghost" href="../hub/">Back to NOVA Websites</a></div>
    </section>''', 1)
ai_path.write_text(ai, encoding='utf-8')

# Docs refresh.
docs = root / 'docs/CLOUDFLARE_SETUP.md'
text = docs.read_text(encoding='utf-8') if docs.exists() else '# Cloudflare Pages Setup\n'
if 'Launch-ready site notes' not in text:
    text += '''

## Launch-ready site notes

This monorepo now contains 9 independent static sites under `sites/`.

Recommended first deploy order:

1. `sites/customer-support-agent` — fastest $150-$299 setup offer.
2. `sites/lead-rescue` — $299 audit / $999 setup local lead capture offer.
3. `sites/perth-tech-care` and `sites/perth-it-business` — local Perth service credibility.
4. `sites/ai-enabled-dev-shop` — proof of AI-enabled build capability.
5. Content/support sites: `pokemon-tcg-blog`, `cyber-security-blog`, `game-design`.
6. `sites/hub` — public/internal index once domains/subdomains exist.

Cloudflare Pages settings for each site:

- Framework preset: None
- Build command: blank
- Root directory: the relevant `sites/<name>` folder
- Build output directory: `/`

Run before deployment:

```bash
python3 scripts/validate-sites.py
python3 -m http.server 8899
```
'''
docs.write_text(text, encoding='utf-8')

print('Launch-ready site updates applied')
