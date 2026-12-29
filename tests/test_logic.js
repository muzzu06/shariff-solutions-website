const fs = require("fs"), assert = require("assert");
const html = fs.readFileSync(__dirname + "/../index.html", "utf8");
const css = fs.readFileSync(__dirname + "/../styles.css", "utf8");
const { waLink, validateLead, buildLeadMessage, WHATSAPP_NUMBER } = require("../app.js");
let n = 0; const t = (name, fn) => { fn(); n++; console.log("ok -", name); };

t("SEO meta present", () => {
  assert(html.includes('name="description"')); assert(html.includes("og:title"));
  assert(html.includes("application/ld+json")); assert(html.includes('name="viewport"'));
});
t("both products + demo links", () => {
  assert(html.includes("ResolveAI Helpdesk")); assert(html.includes("ResolveAI AfterSales"));
  assert(html.includes("https://muzzu06.github.io/ai-helpdesk-demo/"));
  assert(html.includes("https://muzzu06.github.io/resolveai-aftersales-demo/"));
});
t("integrations named", () => { assert(html.includes("ServiceNow")); assert(html.includes("Zendesk")); });
t("aftersales flow + audit", () => {
  assert(/invoice/i.test(html)); assert(/audit log/i.test(html)); assert(/WhatsApp updates/i.test(html));
});
t("free trial pricing", () => { assert(html.includes("1 month free")); assert(html.includes("₹4,999")); assert(html.includes("₹24,999")); });
t("founder about, no false clients", () => {
  assert(html.includes("Mohammed Muzammil Shariff"));
  assert(!/trusted by|our clients include|testimonial/i.test(html));
});
t("faq + contact form", () => { assert((html.match(/<details>/g) || []).length >= 5); assert(html.includes("contactForm")); });
t("whatsapp number + prefilled lead message", () => {
  assert.strictEqual(WHATSAPP_NUMBER, "919986558406");
  assert(html.includes("https://wa.me/919986558406"));
  const msg = buildLeadMessage({ name: "Imran Khan", business: "City Electronics", product: "ResolveAI AfterSales (retail store)", phone: "+91 99999 99999", message: "2 stores" });
  assert(msg.includes("1 month free trial")); assert(msg.includes("City Electronics")); assert(msg.includes("2 stores"));
  const url = waLink(WHATSAPP_NUMBER, msg);
  assert(url.startsWith("https://wa.me/919986558406?text="));
  assert(decodeURIComponent(url.split("?text=")[1]).includes("Name: Imran Khan"));
  assert(/press Send there/.test(html)); // honest: nothing submitted until user sends
});
t("lead validation", () => {
  assert.deepStrictEqual(validateLead({ name: "A B", business: "Shop", phone: "+91 99999 99999" }), []);
  assert(validateLead({ name: "", business: "", phone: "123" }).length === 3);
});
t("logo red slate redesign + clearer headline", () => {
  assert(css.includes("#d90429")); assert(css.includes("#5b6575"));
  assert(html.includes("Support that follows through"));
  assert(html.includes('content="#ffffff"'));
  assert((html.match(/assets\/logo\.jpg/g) || []).length >= 3);
  assert(css.includes("skewX(-8deg)")); assert(/font-style:italic/.test(css));
  const fs2 = require("fs");
  assert(fs2.existsSync(__dirname + "/../assets/logo.jpg"));
  assert(fs2.existsSync(__dirname + "/../assets/logo.png"));
});
t("sample job tracking card hero", () => {
  assert(html.includes("tracking-card")); assert(html.includes("Sample live jobs"));
  assert(/TV installation/.test(html)); assert(/Technician assigned/.test(html));
  assert(/VPN not connecting/.test(html)); assert(/Sample data/.test(html));
});
t("floating button mobile overlap fix", () => {
  assert(css.includes("env(safe-area-inset-bottom)"));
  assert(css.includes(".fab.hidden"));
  const app = fs.readFileSync(__dirname + "/../app.js", "utf8");
  assert(app.includes("IntersectionObserver"));
});
console.log(n + "/" + n + " tests pass");
