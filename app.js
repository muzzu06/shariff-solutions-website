// Shariff Solutions website — WhatsApp lead flow, no backend.
var WHATSAPP_NUMBER = "919986558406";

function waLink(number, text) {
  if (!number) return "#contact";
  return "https://wa.me/" + number + "?text=" + encodeURIComponent(text || "Hi Shariff Solutions, I want the 1 month free trial.");
}
function buildLeadMessage(d) {
  var lines = [
    "Hi Shariff Solutions, I want the 1 month free trial.",
    "",
    "Name: " + (d.name || ""),
    "Business: " + (d.business || ""),
    "Interested in: " + (d.product || ""),
    "Phone / WhatsApp: " + (d.phone || "")
  ];
  if (d.message && d.message.trim()) lines.push("Message: " + d.message.trim());
  return lines.join("\n");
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
  // Hide the floating button while the contact section/footer is on screen
  // so it never overlaps the form or footer links, especially on mobile.
  var fab = document.querySelector(".fab"), contact = document.getElementById("contact");
  if (fab && contact && "IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      fab.classList.toggle("hidden", entries[0].isIntersecting);
    }, { threshold: 0.08 }).observe(contact);
  }
  document.getElementById("contactForm").addEventListener("submit", function (e) {
    e.preventDefault();
    var f = new FormData(e.target), d = {};
    f.forEach(function (v, k) { d[k] = v; });
    var errors = validateLead(d), note = document.getElementById("formNote");
    if (errors.length) { note.textContent = "Please fill: " + errors.join(", ") + "."; return; }
    var url = waLink(WHATSAPP_NUMBER, buildLeadMessage(d));
    var opened = window.open(url, "_blank", "noopener");
    note.innerHTML = "";
    if (opened) {
      note.textContent = "Opening WhatsApp with your details prefilled — press Send there to reach us. Nothing is submitted until you do.";
    } else {
      // Honest fallback if the popup was blocked: give a tappable link.
      note.appendChild(document.createTextNode("WhatsApp did not open automatically. "));
      var a = document.createElement("a");
      a.href = url; a.target = "_blank"; a.rel = "noopener";
      a.textContent = "Tap here to send your details on WhatsApp";
      note.appendChild(a);
      note.appendChild(document.createTextNode(" — or message us at +91 99865 58406."));
    }
  });
}
if (typeof module !== "undefined") module.exports = { waLink: waLink, validateLead: validateLead, buildLeadMessage: buildLeadMessage, WHATSAPP_NUMBER: WHATSAPP_NUMBER };
