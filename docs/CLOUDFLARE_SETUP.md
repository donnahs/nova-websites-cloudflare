# Cloudflare Pages Setup

## Current status

GitHub is authenticated on this machine.

Cloudflare Wrangler is installed through `npx`, but Cloudflare is **not authenticated yet**:

```text
npx wrangler whoami
# You are not authenticated. Please run `wrangler login`.
```

So NOVA can prepare and push the GitHub repo now. Matt needs to do the Cloudflare login/browser step once.

---

## Option A — easiest: Cloudflare dashboard + GitHub connection

Use this for v1.

1. Open Cloudflare dashboard.
2. Go to **Workers & Pages**.
3. Click **Create application**.
4. Choose **Pages**.
5. Choose **Connect to Git**.
6. Select repo:

```text
donnahs/nova-websites-cloudflare
```

7. Create one Pages project per site:

### Hub

```text
Project name: matt-websites-hub
Production branch: main
Framework preset: None
Build command: leave blank
Build output directory: /
Root directory: sites/hub
```

### Customer Support Agent

```text
Project name: matt-customer-support-agent
Production branch: main
Framework preset: None
Build command: leave blank
Build output directory: /
Root directory: sites/customer-support-agent
```

### AI Enabled Dev Shop

```text
Project name: matt-ai-enabled-dev-shop
Production branch: main
Framework preset: None
Build command: leave blank
Build output directory: /
Root directory: sites/ai-enabled-dev-shop
```

### PerthTechCare

```text
Project name: matt-perth-tech-care
Production branch: main
Framework preset: None
Build command: leave blank
Build output directory: /
Root directory: sites/perth-tech-care
```

### Lead Rescue

```text
Project name: matt-lead-rescue
Production branch: main
Framework preset: None
Build command: leave blank
Build output directory: /
Root directory: sites/lead-rescue
```

Repeat for the remaining content sites using `deploy-targets.json`.

---

## Option B — CLI direct upload after Cloudflare login

Run once manually:

```bash
npx wrangler login
```

Then deploy any site with:

```bash
./scripts/deploy-site.sh customer-support-agent
./scripts/deploy-site.sh ai-enabled-dev-shop
./scripts/deploy-site.sh perth-tech-care
./scripts/deploy-site.sh lead-rescue
./scripts/deploy-site.sh hub
```

This creates/uploads to Cloudflare Pages project names like:

```text
matt-customer-support-agent
matt-ai-enabled-dev-shop
matt-perth-tech-care
```

---

## Domain setup

Cheapest path:

1. Buy one domain.
2. Add it to Cloudflare DNS.
3. Use subdomains for each site.

Suggested map:

```text
mattdonnelly.dev                  -> matt-websites-hub
supportagent.mattdonnelly.dev     -> matt-customer-support-agent
ai.mattdonnelly.dev               -> matt-ai-enabled-dev-shop
leadrescue.mattdonnelly.dev       -> matt-lead-rescue
perthtechcare.mattdonnelly.dev    -> matt-perth-tech-care
games.mattdonnelly.dev            -> matt-game-design
tcg.mattdonnelly.dev              -> matt-pokemon-tcg-blog
cyber.mattdonnelly.dev            -> matt-cyber-security-blog
```

In each Pages project:

```text
Custom domains -> Set up a domain -> enter subdomain -> Continue
```

If the domain is managed in Cloudflare, DNS + SSL are handled automatically.

---

## Rule

Do not buy 5 domains yet. Launch under one domain first. Buy niche domains only after a site gets leads.
