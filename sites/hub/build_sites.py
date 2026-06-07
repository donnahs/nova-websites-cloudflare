from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).parent

sites = {
    "game-design": {
        "title": "Matt Donnelly Game Design",
        "kicker": "Perth game systems, prototypes, and tabletop-digital design",
        "hero": "Game systems that feel good before they look expensive.",
        "sub": "I design playable loops, card systems, RPG mechanics, prototype tools, and technical game documents for indie teams, educators, and solo creators.",
        "cta": "Start a prototype brief",
        "alt": "See design services",
        "accent": "#0099ff",
        "bg": "#000000",
        "surface": "rgba(255,255,255,.08)",
        "text": "#ffffff",
        "muted": "#a6a6a6",
        "font": "Inter",
        "font_link": "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Azeret+Mono:wght@400;500&display=swap",
        "style": "dark",
        "nav": ["Services", "Process", "Portfolio", "Contact"],
        "cards": [
            ("Game Design Docs", "Clear GDDs, mechanics specs, player loops, economies, balancing notes, and production-ready feature briefs."),
            ("Playable Prototypes", "Fast HTML/JS, Unity, Godot, or paper-first prototypes to prove whether the core loop is worth building."),
            ("TCG / Card Systems", "Starter decks, card taxonomies, rarity curves, prize maps, turn structure, combat math, and balance testing."),
            ("Technical Implementation", "Developer-friendly specs for programmers: state machines, data schemas, combat formulas, and test cases."),
        ],
        "sections": [
            ("Prototype Sprint", "A one-week sprint that turns a loose idea into a playable slice, a design doc, and a next-build checklist."),
            ("Systems Audit", "Already have a game? I can audit the loop, progression, onboarding, economy, or battle system and give practical fixes."),
            ("Best fit", "Indie teams, solo devs, tabletop creators, educators, and businesses wanting interactive training or simulation."),
        ],
        "quote": "If the loop is boring in grey boxes, art will not save it.",
        "contact": "Email: Mattdonnelly@yahoo.com.au | Perth, WA",
    },
    "it-business": {
        "title": "PerthTechCare",
        "kicker": "Local IT support, websites, repairs, and practical automation",
        "hero": "Useful tech help for small Perth businesses and home offices.",
        "sub": "Simple websites, device troubleshooting, workflow cleanup, quote/contact forms, Google Business support, and practical AI setup without agency fluff.",
        "cta": "Book a quick tech check",
        "alt": "View services",
        "accent": "#171717",
        "bg": "#ffffff",
        "surface": "#ffffff",
        "text": "#171717",
        "muted": "#4d4d4d",
        "font": "Geist",
        "font_link": "https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600&family=Geist+Mono:wght@400;500&display=swap",
        "style": "light",
        "nav": ["Services", "Pricing", "Local", "Contact"],
        "cards": [
            ("Starter Websites", "$499-$899 one-page websites with call button, map, services, reviews link, photos, and enquiry form."),
            ("Google Business Cleanup", "Profile basics, service list, photos checklist, review link, and website/contact consistency."),
            ("Home / Small Office IT", "Device setup, printer/network pain, backups, email, software cleanup, and safe password basics."),
            ("Practical Automation", "Simple lead trackers, quote follow-up templates, forms, Airtable/Sheets workflows, and AI reply drafts."),
        ],
        "sections": [
            ("No giant agency package", "Fixed-scope jobs, plain English, useful setup, and handover notes so you are not trapped."),
            ("Best first offer", "A $99 local tech check or a $499 starter website is the easiest foot in the door."),
            ("Perth focus", "Built for local operators who want phone calls and quote requests, not a bloated brand strategy project."),
        ],
        "quote": "If one extra job finds you this month, the website starts paying for itself.",
        "contact": "Email: Mattdonnelly@yahoo.com.au | Phone: 0487 589 629",
    },
    "pokemon-tcg-blog": {
        "title": "Prize Map TCG",
        "kicker": "Pokemon TCG improvement, deck logs, collection strategy, and player notes",
        "hero": "A Pokemon TCG blog for players who want to improve without blaming luck every round.",
        "sub": "Match journals, deck testing notes, prize mapping habits, local play prep, collection discipline, and practical articles for casual-to-competitive players.",
        "cta": "Read starter articles",
        "alt": "Download match log",
        "accent": "#e3350d",
        "bg": "#fffaf2",
        "surface": "#ffffff",
        "text": "#202124",
        "muted": "#5f6368",
        "font": "Inter",
        "font_link": "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap",
        "style": "tcg",
        "nav": ["Articles", "Deck Logs", "Tools", "About"],
        "cards": [
            ("Prize Mapping", "Simple routines to track prizes, outs, deck knowledge, and game-winning lines."),
            ("Match Diary", "A structure for logging games without writing essays after every round."),
            ("Deck Testing", "Test lists with purpose: what changed, why, what matchup improved, what got worse."),
            ("Collection Sense", "Track cards like a player, not a hoarder: staples, trade targets, rotation risk, and playable value."),
        ],
        "sections": [
            ("First article", "The 10-minute post-round review that actually makes you better."),
            ("Lead magnet", "Free printable match log that becomes a Gumroad product later."),
            ("Content lane", "Local event prep, deck diary, budget upgrades, and lessons learned from bad games."),
        ],
        "quote": "Variance is real. So are bad notes, bad sequencing, and bad testing habits.",
        "contact": "Pokemon is a trademark of Nintendo/Creatures/Game Freak. Fan blog concept, unaffiliated.",
    },
    "cyber-security-blog": {
        "title": "Cyber Field Notes",
        "kicker": "Practical cyber security study notes, labs, and small-business safety",
        "hero": "Cyber security explained like field work, not corporate theatre.",
        "sub": "Hands-on notes for Linux, networking, web security, blue team habits, small-business risk, password hygiene, backups, and incident response basics.",
        "cta": "Read field notes",
        "alt": "Start the safety checklist",
        "accent": "#c2ef4e",
        "bg": "#1f1633",
        "surface": "rgba(255,255,255,.10)",
        "text": "#ffffff",
        "muted": "#e5e7eb",
        "font": "Rubik",
        "font_link": "https://fonts.googleapis.com/css2?family=Rubik:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap",
        "style": "security",
        "nav": ["Notes", "Labs", "Checklists", "About"],
        "cards": [
            ("Small Business Basics", "Passwords, MFA, backups, email safety, updates, device inventory, and recovery planning."),
            ("Home Lab Notes", "Linux, networking, logging, packet capture, vulnerable labs, and repeatable practice tasks."),
            ("Blue Team Habits", "Detection thinking, triage notes, incident timelines, and practical defensive workflows."),
            ("Plain-English Guides", "No fear-mongering. Explain the actual risk, the fix, and the cost of ignoring it."),
        ],
        "sections": [
            ("First article", "The small-business cyber checklist I would run before buying any security tool."),
            ("Career angle", "Use this as a public learning portfolio for cyber, electronics, and technician roles."),
            ("Service angle", "Offer a $99 safety check for local small businesses once the checklist is polished."),
        ],
        "quote": "Security starts with boring things done consistently.",
        "contact": "Educational content only. No exploit instructions against real systems.",
    },
}

def html_for(slug, s):
    dark = s['style'] in {'dark','security'}
    is_light = s['style'] == 'light'
    shadow = "0 0 0 1px rgba(0,0,0,.08), 0 12px 32px rgba(0,0,0,.06)" if is_light else "0 0 0 1px rgba(255,255,255,.14), 0 24px 80px rgba(0,0,0,.28)"
    cards = "\n".join([f"""
      <article class='card'>
        <span class='number'>0{i}</span>
        <h3>{title}</h3>
        <p>{body}</p>
      </article>""" for i,(title,body) in enumerate(s['cards'],1)])
    sections = "\n".join([f"""
      <div class='strip-item'>
        <strong>{title}</strong>
        <span>{body}</span>
      </div>""" for title,body in s['sections']])
    nav = "".join([f"<a href='#{n.lower().split()[0]}'>{n}</a>" for n in s['nav']])
    return dedent(f"""
    <!doctype html>
    <html lang='en'>
    <head>
      <meta charset='utf-8'>
      <meta name='viewport' content='width=device-width, initial-scale=1'>
      <title>{s['title']}</title>
      <meta name='description' content='{s['sub']}'>
      <link rel='preconnect' href='https://fonts.googleapis.com'>
      <link rel='preconnect' href='https://fonts.gstatic.com' crossorigin>
      <link href='{s['font_link']}' rel='stylesheet'>
      <style>
        :root {{
          --bg: {s['bg']}; --surface: {s['surface']}; --text: {s['text']}; --muted: {s['muted']}; --accent: {s['accent']};
          --shadow: {shadow}; --max: 1160px;
        }}
        * {{ box-sizing: border-box; }}
        html {{ scroll-behavior: smooth; }}
        body {{ margin: 0; font-family: '{s['font']}', system-ui, -apple-system, Segoe UI, sans-serif; background: var(--bg); color: var(--text); }}
        a {{ color: inherit; text-decoration: none; }}
        .noise {{ position: fixed; inset: 0; pointer-events:none; opacity:.055; background-image: radial-gradient(circle at 1px 1px, var(--text) 1px, transparent 0); background-size: 24px 24px; }}
        header {{ position: sticky; top: 0; z-index: 5; backdrop-filter: blur(18px); background: color-mix(in srgb, var(--bg) 84%, transparent); border-bottom: 1px solid color-mix(in srgb, var(--text) 12%, transparent); }}
        .nav {{ max-width: var(--max); margin: auto; display:flex; align-items:center; justify-content:space-between; min-height:72px; padding:0 22px; }}
        .brand {{ font-weight:700; letter-spacing:-.04em; display:flex; align-items:center; gap:10px; }}
        .mark {{ width:28px; height:28px; border-radius:9px; background:var(--accent); box-shadow:0 0 32px color-mix(in srgb, var(--accent) 42%, transparent); }}
        nav {{ display:flex; gap:22px; color:var(--muted); font-size:14px; font-weight:500; }}
        nav a:hover {{ color:var(--text); }}
        .hero {{ max-width: var(--max); margin:auto; padding:96px 22px 72px; display:grid; grid-template-columns: 1.08fr .92fr; gap:44px; align-items:center; }}
        .kicker {{ color: var(--accent); font-family: 'JetBrains Mono','Azeret Mono','Geist Mono',monospace; text-transform: uppercase; letter-spacing:.12em; font-size:12px; font-weight:700; }}
        h1 {{ font-size: clamp(46px, 7vw, 92px); line-height:.92; margin:18px 0 22px; letter-spacing:-.07em; text-wrap:balance; }}
        .hero p {{ font-size: clamp(17px, 2vw, 21px); line-height:1.55; color:var(--muted); max-width:690px; }}
        .actions {{ display:flex; flex-wrap:wrap; gap:12px; margin-top:30px; }}
        .btn {{ min-height:46px; display:inline-flex; align-items:center; justify-content:center; border-radius:999px; padding:0 20px; font-weight:700; box-shadow: var(--shadow); }}
        .btn.primary {{ background: var(--text); color: var(--bg); }}
        .btn.secondary {{ background: var(--surface); color: var(--text); }}
        .panel {{ min-height: 430px; background: var(--surface); border-radius: 28px; box-shadow: var(--shadow); padding:22px; position:relative; overflow:hidden; }}
        .panel:before {{ content:''; position:absolute; width:280px; height:280px; right:-80px; top:-70px; border-radius:50%; background: radial-gradient(circle, color-mix(in srgb, var(--accent) 62%, transparent), transparent 67%); filter: blur(5px); opacity:.75; }}
        .mock-window {{ position:relative; z-index:1; border-radius:20px; background: color-mix(in srgb, var(--bg) 82%, var(--surface)); box-shadow: var(--shadow); overflow:hidden; }}
        .bar {{ display:flex; gap:7px; padding:14px; border-bottom:1px solid color-mix(in srgb, var(--text) 12%, transparent); }}
        .dot {{ width:10px; height:10px; border-radius:50%; background:var(--accent); opacity:.8; }}
        .mock-body {{ padding:22px; display:grid; gap:14px; }}
        .line {{ height:14px; border-radius:999px; background: color-mix(in srgb, var(--text) 18%, transparent); }}
        .line.big {{ height:58px; border-radius:16px; background: linear-gradient(90deg, var(--accent), color-mix(in srgb, var(--accent) 15%, transparent)); }}
        .mini-grid {{ display:grid; grid-template-columns:repeat(2,1fr); gap:12px; }}
        .mini {{ height:92px; border-radius:18px; background: color-mix(in srgb, var(--text) 9%, transparent); border:1px solid color-mix(in srgb, var(--text) 12%, transparent); }}
        .section {{ max-width: var(--max); margin:auto; padding:76px 22px; }}
        .section-head {{ display:flex; justify-content:space-between; align-items:end; gap:30px; margin-bottom:26px; }}
        h2 {{ font-size: clamp(32px, 4vw, 56px); line-height:1; letter-spacing:-.055em; margin:0; max-width:720px; }}
        .section-head p {{ color:var(--muted); max-width:390px; line-height:1.55; }}
        .cards {{ display:grid; grid-template-columns:repeat(4,1fr); gap:14px; }}
        .card {{ padding:22px; border-radius:22px; background:var(--surface); box-shadow:var(--shadow); min-height:244px; }}
        .number {{ color:var(--accent); font-family:'JetBrains Mono','Azeret Mono','Geist Mono',monospace; font-size:12px; font-weight:700; }}
        .card h3 {{ font-size:21px; letter-spacing:-.035em; margin:42px 0 12px; }}
        .card p {{ color:var(--muted); line-height:1.55; margin:0; }}
        .strip {{ display:grid; gap:12px; }}
        .strip-item {{ display:grid; grid-template-columns: 220px 1fr; gap:20px; padding:20px 0; border-bottom:1px solid color-mix(in srgb, var(--text) 14%, transparent); }}
        .strip-item strong {{ color:var(--accent); }}
        .strip-item span {{ color:var(--muted); line-height:1.55; }}
        blockquote {{ margin:0; padding:44px; border-radius:28px; background:var(--surface); box-shadow:var(--shadow); font-size:clamp(28px,4vw,54px); line-height:1.05; letter-spacing:-.055em; }}
        footer {{ max-width: var(--max); margin:auto; padding:40px 22px 70px; color:var(--muted); display:flex; justify-content:space-between; gap:20px; border-top:1px solid color-mix(in srgb, var(--text) 14%, transparent); }}
        @media (max-width: 900px) {{ .hero {{ grid-template-columns:1fr; padding-top:62px; }} nav {{ display:none; }} .cards {{ grid-template-columns:1fr 1fr; }} .section-head {{ display:block; }} }}
        @media (max-width: 620px) {{ .cards {{ grid-template-columns:1fr; }} .strip-item {{ grid-template-columns:1fr; gap:6px; }} footer {{ display:block; }} .panel {{ min-height:310px; }} }}
      </style>
    </head>
    <body>
      <div class='noise'></div>
      <header><div class='nav'><a class='brand' href='#top'><span class='mark'></span>{s['title']}</a><nav>{nav}</nav></div></header>
      <main id='top'>
        <section class='hero'>
          <div>
            <div class='kicker'>{s['kicker']}</div>
            <h1>{s['hero']}</h1>
            <p>{s['sub']}</p>
            <div class='actions'><a class='btn primary' href='mailto:Mattdonnelly@yahoo.com.au'>{s['cta']}</a><a class='btn secondary' href='#services'>{s['alt']}</a></div>
          </div>
          <aside class='panel' aria-label='Website visual preview'>
            <div class='mock-window'>
              <div class='bar'><span class='dot'></span><span class='dot'></span><span class='dot'></span></div>
              <div class='mock-body'><div class='line big'></div><div class='line' style='width:86%'></div><div class='line' style='width:62%'></div><div class='mini-grid'><div class='mini'></div><div class='mini'></div><div class='mini'></div><div class='mini'></div></div></div>
            </div>
          </aside>
        </section>
        <section class='section' id='services'>
          <div class='section-head'><h2>Built around practical outcomes, not filler pages.</h2><p>Each section is written as draft sales/content copy Matt can refine and publish.</p></div>
          <div class='cards'>{cards}
          </div>
        </section>
        <section class='section' id='process'>
          <div class='section-head'><h2>Use this site as a first public proof asset.</h2><p>Ship now, then replace draft copy with real photos, case studies, articles, or offers.</p></div>
          <div class='strip'>{sections}</div>
        </section>
        <section class='section'><blockquote>{s['quote']}</blockquote></section>
      </main>
      <footer><span>{s['contact']}</span><span>Draft v1 built by NOVA for Matt Donnelly.</span></footer>
    </body>
    </html>
    """).strip()

hub_cards = []
for slug, s in sites.items():
    site_dir = ROOT / slug
    site_dir.mkdir(exist_ok=True)
    (site_dir / "index.html").write_text(html_for(slug, s), encoding="utf-8")
    hub_cards.append(f"<a class='site-card' href='{slug}/'><span>{s['kicker']}</span><strong>{s['title']}</strong><p>{s['hero']}</p></a>")

hub = f"""<!doctype html>
<html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'><title>Matt Donnelly Website Sprint</title>
<link href='https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600;700&family=Geist+Mono:wght@400;500&display=swap' rel='stylesheet'>
<style>*{{box-sizing:border-box}}body{{margin:0;font-family:Geist,system-ui,sans-serif;background:#0b0b0c;color:#fff}}main{{max-width:1120px;margin:auto;padding:70px 22px}}h1{{font-size:clamp(42px,7vw,88px);line-height:.9;letter-spacing:-.07em;margin:0 0 18px}}.lead{{font-size:20px;color:#aaa;line-height:1.55;max-width:760px}}.grid{{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin-top:42px}}.site-card{{display:block;padding:28px;border-radius:24px;background:#151518;box-shadow:0 0 0 1px rgba(255,255,255,.11);text-decoration:none;color:#fff;min-height:240px}}.site-card:hover{{background:#1c1c20}}span{{font-family:'Geist Mono',monospace;color:#8ef;letter-spacing:.08em;text-transform:uppercase;font-size:12px}}strong{{display:block;font-size:28px;letter-spacing:-.04em;margin:60px 0 12px}}p{{color:#aaa;line-height:1.55}}@media(max-width:760px){{.grid{{grid-template-columns:1fr}}}}</style></head>
<body><main><h1>Four launch-ready website drafts.</h1><p class='lead'>A small portfolio of static sites Matt can publish, edit, or use as lead-gen/content proof. Built as separate folders so each can become its own domain later.</p><section class='grid'>{''.join(hub_cards)}</section></main></body></html>"""
(ROOT / "index.html").write_text(hub, encoding="utf-8")

readme = """# Four Business Websites Sprint

Built by NOVA for Matt Donnelly.

## Sites
- `game-design/` - game design business landing page
- `it-business/` - PerthTechCare / IT support business landing page
- `pokemon-tcg-blog/` - Pokemon TCG blog/content site
- `cyber-security-blog/` - cyber security blog/content site
- `index.html` - local launcher hub

## Run locally
```bash
python3 -m http.server 8798
```

Then open:
- http://127.0.0.1:8798/
- http://127.0.0.1:8798/game-design/
- http://127.0.0.1:8798/it-business/
- http://127.0.0.1:8798/pokemon-tcg-blog/
- http://127.0.0.1:8798/cyber-security-blog/

## Next
Replace draft copy with real photos, real services, and one clear CTA per site.
"""
(ROOT / "README.md").write_text(readme, encoding="utf-8")
print("built", len(sites), "sites in", ROOT)
