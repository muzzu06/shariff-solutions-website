const fs = require("fs"), assert = require("assert");
const html = fs.readFileSync(__dirname + "/../index.html", "utf8");
const { waLink, validateLead } = require("../app.js");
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
t("whatsapp placeholder safe", () => {
  assert.strictEqual(waLink(""), "#contact");
  assert(waLink("919999999999", "hi there").startsWith("https://wa.me/919999999999?text=hi%20there"));
});
t("lead validation", () => {
  assert.deepStrictEqual(validateLead({ name: "A B", business: "Shop", phone: "+91 99999 99999" }), []);
  assert(validateLead({ name: "", business: "", phone: "123" }).length === 3);
});
console.log(n + "/" + n + " tests pass");
