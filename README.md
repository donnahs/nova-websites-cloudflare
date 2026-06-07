# NOVA Websites Cloudflare Monorepo

Static website hosting setup for Matt Donnelly.

## Stack

- **Cloudflare Pages** = hosting
- **Cloudflare DNS** = domains + SSL
- **GitHub** = source storage
- **Monorepo** = one GitHub repo, many deployable site folders

## Sites

Each folder under `sites/` can become its own Cloudflare Pages project.

```text
sites/hub                    # launcher / portfolio hub
sites/ai-enabled-dev-shop    # AI Enabled Dev Shop
sites/perth-tech-care        # PerthTechCare
sites/game-design            # game design business
sites/perth-it-business      # Perth IT landing page
sites/pokemon-tcg-blog       # Pokemon TCG content site
sites/cyber-security-blog    # cyber/security notes site
sites/customer-support-agent # support agent MVP / product page
sites/lead-rescue            # lead rescue outreach pack
```

## Local verify

```bash
python3 scripts/validate-sites.py
python3 -m http.server 8899
```

Open:

```text
http://127.0.0.1:8899/sites/hub/
```

## Cloudflare Pages setup

See:

```text
docs/CLOUDFLARE_SETUP.md
```

## Deployment model

Recommended v1:

```text
GitHub repo: donnahs/nova-websites-cloudflare
Cloudflare Pages: one Pages project per site folder
Domain: one main domain + subdomains
```

Example:

```text
mattdonnelly.dev                  -> sites/hub
ai.mattdonnelly.dev               -> sites/ai-enabled-dev-shop
supportagent.mattdonnelly.dev     -> sites/customer-support-agent
leadrescue.mattdonnelly.dev       -> sites/lead-rescue
perthtechcare.mattdonnelly.dev    -> sites/perth-tech-care
```
