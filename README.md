# Shariff Solutions — Website

Company website for **Shariff Solutions** and its ResolveAI products.

- **ResolveAI AfterSales (flagship / hero product)** — demo/installation registration, service & complaint handling for retail/appliance stores, with customer + manager WhatsApp updates and an audit log. Live demo: https://muzzu06.github.io/resolveai-aftersales-demo/
- **ResolveAI Helpdesk (secondary)** — AI L1/L2 service desk for IT companies & MSPs, integrating with ServiceNow, Zendesk, Jira Service Management, Freshdesk and ConnectWise. Live demo: https://muzzu06.github.io/ai-helpdesk-demo/

![Website preview](docs/demo.png)

## Run
Open `index.html` directly, or `python3 -m http.server 8000` in this folder. No build step, no dependencies. Mobile-first responsive design.

## Notes / honesty
- Contact form opens WhatsApp to Shariff Solutions (+91 99865 58406) with the lead details prefilled; nothing is submitted until the visitor presses Send in WhatsApp. If the popup is blocked, an honest tappable fallback link is shown.
- Design: white / red / slate logo-matched premium theme, sample AfterSales job-tracking card in the hero (fictional data, labelled as sample).
- Pricing shown with 1-month free trial offer; no client logos/testimonials claimed.
- SEO: meta description, Open Graph, Twitter card, canonical, JSON-LD Organization schema. Update canonical/OG URL when a custom domain is connected.

## Tests
`node tests/test_logic.js` — SEO, products/demo links, integrations, pricing, FAQ, form validation, WhatsApp lead message, tracking card, floating-button mobile fix.


Logo: `assets/logo.jpg` / `assets/logo.png` (tight crop of supplied Shariff Solutions logo), used in nav, hero and footer.
