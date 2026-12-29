# Shariff Solutions — Website

Company website for **Shariff Solutions** and its ResolveAI products.

- **ResolveAI Helpdesk** — AI L1/L2 service desk for IT companies & MSPs, integrating with ServiceNow, Zendesk, Jira Service Management, Freshdesk and ConnectWise. Live demo: https://muzzu06.github.io/ai-helpdesk-demo/
- **ResolveAI AfterSales** — demo/installation registration, service & complaint handling for retail/appliance stores, with customer + manager WhatsApp updates and an audit log. Live demo: https://muzzu06.github.io/resolveai-aftersales-demo/

![Website preview](docs/demo.png)

## Run
Open `index.html` directly, or `python3 -m http.server 8000` in this folder. No build step, no dependencies. Mobile-first responsive design.

## Notes / honesty
- Contact form is a mock: leads are stored in browser `localStorage` only. Wire to a backend/form service before launch.
- WhatsApp CTA uses a placeholder: set `WHATSAPP_NUMBER` in `app.js`.
- Pricing shown with 1-month free trial offer; no client logos/testimonials claimed.
- SEO: meta description, Open Graph, Twitter card, canonical, JSON-LD Organization schema. Update canonical/OG URL when a custom domain is connected.

## Tests
`node tests/test_logic.js` — SEO, products/demo links, integrations, pricing, FAQ, form validation, WhatsApp link safety.
