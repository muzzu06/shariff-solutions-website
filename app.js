// Shariff Solutions website — small interactions, no backend.
var WHATSAPP_NUMBER = ""; // TODO: add business WhatsApp number, e.g. "919999999999"

function waLink(number, text) {
  if (!number) return "#contact";
  return "https://wa.me/" + number + "?text=" + encodeURIComponent(text || "Hi Shariff Solutions, I want the 1 month free trial.");
}
function validateLead(d) {
  var errors = [];
  if (!d.name || d.name.trim().length < 2) errors.push("name");
  if (!d.business || d.business.trim().length < 2) errors.push("business");
  if (!d.phone || d.phone.replace(/\D/g, "").length < 10) errors.push("phone");
  return errors;
}
if (typeof document !== "undefined") {
  document.getElementById("year").textContent = new Date().getFullYear();
  var btn = document.getElementById("menuBtn"), nav = document.getElementById("navLinks");
  btn.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    btn.setAttribute("aria-expanded", open);
  });
  nav.addEventListener("click", function () { nav.classList.remove("open"); });
  var wa = document.getElementById("waBtn");
  wa.href = waLink(WHATSAPP_NUMBER);
  document.getElementById("contactForm").addEventListener("submit", function (e) {
    e.preventDefault();
    var f = new FormData(e.target), d = {};
    f.forEach(function (v, k) { d[k] = v; });
    var errors = validateLead(d), note = document.getElementById("formNote");
    if (errors.length) { note.textContent = "Please fill: " + errors.join(", ") + "."; return; }
    var leads = JSON.parse(localStorage.getItem("shariff-leads") || "[]");
    leads.push(Object.assign({ at: new Date().toISOString() }, d));
    localStorage.setItem("shariff-leads", JSON.stringify(leads));
    note.textContent = "✅ Thanks " + d.name.split(" ")[0] + "! Request saved. We will contact " + d.business + " within one business day about your free month.";
    e.target.reset();
  });
}
if (typeof module !== "undefined") module.exports = { waLink: waLink, validateLead: validateLead };
