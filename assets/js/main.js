(function () {
  // Mobile nav toggle
  const toggle = document.getElementById("mobile-nav-toggle");
  const nav = document.getElementById("primary-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
    });
  }

  // Apply central config contact placeholders if present
  const cfg = window.SITE_CONFIG || {};
  document.querySelectorAll("[data-phone-link]").forEach(function (el) {
    if (cfg.phoneRaw) el.href = "tel:+" + cfg.phoneRaw;
    if (cfg.phoneDisplay && el.dataset.phoneText !== "false") el.textContent = cfg.phoneDisplay;
  });
  document.querySelectorAll("[data-wa-link]").forEach(function (el) {
    if (cfg.phoneRaw) {
      const msg = encodeURIComponent(cfg.whatsappText || "");
      el.href = "https://wa.me/" + cfg.phoneRaw + "?text=" + msg;
    }
  });
  document.querySelectorAll("[data-email-link]").forEach(function (el) {
    if (cfg.email) {
      el.href = "mailto:" + cfg.email;
      el.textContent = cfg.email;
    }
  });

  // Interactive Payment Plan Calculator
  const calcSector = document.getElementById("calc-sector");
  const calcSize = document.getElementById("calc-size");
  const calcPref = document.getElementById("calc-pref");

  if (calcSector && calcSize && calcPref) {
    const RATES = {
      model: {
        "5.56": { total: 3995000, down: 1475000, months: 42, inst: 60000, lump: 3380000 },
        "8":    { total: 5490000, down: 1990000, months: 42, inst: 83333, lump: 4650000 },
        "10.89":{ total: 7250000, down: 2550000, months: 42, inst: 111905, lump: 6150000 },
        "14.22":{ total: 9090000, down: 3190000, months: 42, inst: 140476, lump: 7690000 },
        "20":   { total: 12290000, down: 4290000, months: 42, inst: 190476, lump: 10390000 },
        "40":   { total: 23500000, down: 7900000, months: 42, inst: 371428, lump: 19990000 }
      },
      sector_p: {
        "5.56": { total: 4930000, down: 1580000, months: 42, inst: 79762, lump: 4190000 },
        "8":    { total: 6930000, down: 2130000, months: 42, inst: 114286, lump: 5890000 },
        "10.89":{ total: 9165000, down: 2765000, months: 42, inst: 152381, lump: 7790000 },
        "14.22":{ total: 11518000, down: 3418000, months: 42, inst: 192857, lump: 9790000 },
        "20":   { total: 15870000, down: 4670000, months: 42, inst: 266667, lump: 13490000 },
        "40":   { total: 30576000, down: 8976000, months: 42, inst: 514286, lump: 25990000 }
      }
    };

    const fmt = function (n) { return "PKR " + Math.round(n).toLocaleString("en-PK"); };

    const updateCalc = function () {
      const sectorData = RATES[calcSector.value] || RATES.model;
      const base = sectorData[calcSize.value] || sectorData["5.56"];
      const prefPct = parseFloat(calcPref.value) || 0;
      const extra = base.total * prefPct;
      const total = base.total + extra;
      const lump = base.lump + (base.lump * prefPct);
      const savings = total - lump;

      document.getElementById("res-total").textContent = fmt(total);
      document.getElementById("res-down").textContent = fmt(base.down);
      document.getElementById("res-inst").textContent = fmt(base.inst) + " × " + base.months;
      document.getElementById("res-lump").textContent = fmt(lump) + " (Save " + fmt(savings) + ")";
    };

    [calcSector, calcSize, calcPref].forEach(function (el) {
      el.addEventListener("change", updateCalc);
    });
    updateCalc();
  }

  // Contact / Site Visit Form handler (opens WhatsApp with pre-filled details)
  const visitForm = document.getElementById("site-visit-form");
  if (visitForm) {
    visitForm.addEventListener("submit", function (e) {
      e.preventDefault();
      const name = (document.getElementById("vf-name") || {}).value || "";
      const phone = (document.getElementById("vf-phone") || {}).value || "";
      const interest = (document.getElementById("vf-interest") || {}).value || "";
      const note = (document.getElementById("vf-note") || {}).value || "";
      const statusEl = document.getElementById("vf-status");
      if (statusEl) {
        statusEl.textContent = "Thank you, " + name + "! Redirecting to WhatsApp desk...";
      }
      const msg = encodeURIComponent(
        "Faisal Town Phase 2 Inquiry\nName: " + name + "\nPhone: " + phone + "\nInterest: " + interest + "\nMessage: " + note
      );
      const phoneRaw = (window.SITE_CONFIG && window.SITE_CONFIG.phoneRaw) || "923000000000";
      window.open("https://wa.me/" + phoneRaw + "?text=" + msg, "_blank", "noopener");
    });
  }

  // Blog Category Filter
  const filterBtns = document.querySelectorAll("[data-blog-filter]");
  const blogCards = document.querySelectorAll("[data-blog-cat]");
  if (filterBtns.length && blogCards.length) {
    filterBtns.forEach(function (btn) {
      btn.addEventListener("click", function () {
        const cat = btn.getAttribute("data-blog-filter");
        filterBtns.forEach(function (b) {
          b.classList.remove("btn-primary");
          b.classList.add("btn-outline");
        });
        btn.classList.remove("btn-outline");
        btn.classList.add("btn-primary");
        blogCards.forEach(function (card) {
          const c = card.getAttribute("data-blog-cat");
          card.style.display = (cat === "all" || c === cat) ? "" : "none";
        });
      });
    });
  }

})();
