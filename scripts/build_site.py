import json
import os
from datetime import date
import sys
sys.path.insert(0, os.path.dirname(__file__))
from sector_content_helper import build_rich_sector_body
from phase3_blog_data import PHASE3_POSTS
from core_content_helper import (
    expand_home_extra, expand_payment_plan_extra, expand_location_extra,
    expand_master_plan_extra, expand_noc_extra, expand_about_extra,
    expand_contact_extra, expand_blog_article, shared_investor_guide_block
)

ROOT = "/home/antigravity/faisal-town-phase-2"
DOMAIN = "https://faisaltowns.com"
TODAY = "2026-12-24"

STANDARD_RATES = [
    ("5.56 Marla (25×50)", "PKR 3,995,000", "PKR 1,475,000", "PKR 60,000 × 42", "PKR 3,380,000"),
    ("8 Marla (30×60)", "PKR 5,490,000", "PKR 1,990,000", "PKR 83,333 × 42", "PKR 4,650,000"),
    ("10.89 Marla (35×70)", "PKR 7,250,000", "PKR 2,550,000", "PKR 111,905 × 42", "PKR 6,150,000"),
    ("14.22 Marla (40×80)", "PKR 9,090,000", "PKR 3,190,000", "PKR 140,476 × 42", "PKR 7,690,000"),
    ("1 Kanal (50×90)", "PKR 12,290,000", "PKR 4,290,000", "PKR 190,476 × 42", "PKR 10,390,000"),
    ("2 Kanal (75×120)", "PKR 23,500,000", "PKR 7,900,000", "PKR 371,428 × 42", "PKR 19,990,000"),
]

SECTOR_P_RATES = [
    ("5.56 Marla", "PKR 4,930,000", "PKR 1,580,000", "PKR 79,762 × 42", "PKR 4,190,000"),
    ("8 Marla", "PKR 6,930,000", "PKR 2,130,000", "PKR 114,286 × 42", "PKR 5,890,000"),
    ("10.89 Marla", "PKR 9,165,000", "PKR 2,765,000", "PKR 152,381 × 42", "PKR 7,790,000"),
    ("14.22 Marla", "PKR 11,518,000", "PKR 3,418,000", "PKR 192,857 × 42", "PKR 9,790,000"),
    ("1 Kanal", "PKR 15,870,000", "PKR 4,670,000", "PKR 266,667 × 42", "PKR 13,490,000"),
    ("2 Kanal", "PKR 30,576,000", "PKR 8,976,000", "PKR 514,286 × 42", "PKR 25,990,000"),
]

COMMERCIAL_RATES = [
    ("Sector O Commercial (Per Sq.Yd)", "PKR 161,000 / Sq.Yd", "25% Down Payment", "48 Monthly Inst.", "15% Lump Sum Discount"),
    ("Sector O Corner Commercial", "PKR 177,000 / Sq.Yd", "25% Down Payment", "48 Monthly Inst.", "15% Lump Sum Discount"),
    ("Gateway Commercial (12.22 Marla)", "PKR 49,254,000", "PKR 12,358,000", "PKR 768,000 × 48", "PKR 41,875,000"),
    ("Gateway Corner (12.22 Marla)", "PKR 54,143,000", "PKR 13,550,000", "PKR 845,688 × 48", "PKR 46,030,000"),
    ("350ft Boulevard (13.33 Marla)", "PKR 53,726,000", "PKR 13,500,000", "PKR 838,000 × 48", "PKR 45,676,000"),
    ("350ft Boulevard (14.44 Marla)", "PKR 58,198,000", "PKR 14,594,000", "PKR 908,000 × 48", "PKR 49,477,000"),
]


def render_table(rows, col1="Plot Size"):
    trs = "\n".join(
        f"<tr><td><strong>{r[0]}</strong></td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td class='price-highlight'>{r[4]}</td></tr>"
        for r in rows
    )
    return f"""
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>{col1}</th><th>Total Price</th><th>Down Payment</th><th>Monthly Installment</th><th>15% Lump Sum</th></tr>
        </thead>
        <tbody>
          {trs}
        </tbody>
      </table>
    </div>
    """


def render_calc():
    return """
    <div class="calc-box" id="payment-calculator">
      <h3>Interactive Plot Price &amp; 15% Discount Calculator</h3>
      <p>Select your preferred sector, plot size, and category to calculate exact installments and lump-sum savings.</p>
      <div class="calc-grid">
        <div class="form-group">
          <label for="calc-sector">Select Sector / Block</label>
          <select id="calc-sector">
            <option value="model">Model Block (O, Q, R, T), Sector W &amp; K</option>
            <option value="sector_p">Sector P (The Caladan)</option>
          </select>
        </div>
        <div class="form-group">
          <label for="calc-size">Plot Size</label>
          <select id="calc-size">
            <option value="5.56">5.56 Marla (25×50)</option>
            <option value="8">8 Marla (30×60)</option>
            <option value="10.89">10.89 Marla (35×70)</option>
            <option value="14.22">14.22 Marla (40×80)</option>
            <option value="20">1 Kanal (50×90)</option>
            <option value="40">2 Kanal (75×120)</option>
          </select>
        </div>
        <div class="form-group">
          <label for="calc-pref">Prime Location Category</label>
          <select id="calc-pref">
            <option value="0">Standard Plot (0% Extra)</option>
            <option value="0.05">Park Facing (+5%)</option>
            <option value="0.10">Corner OR Main Road (+10%)</option>
            <option value="0.15">Corner + Main Road (+15%)</option>
          </select>
        </div>
      </div>
      <div class="calc-results">
        <div class="calc-metric"><span>Total Plot Price</span><strong id="res-total">—</strong></div>
        <div class="calc-metric"><span>Down Payment</span><strong id="res-down">—</strong></div>
        <div class="calc-metric"><span>Monthly Installment</span><strong id="res-inst">—</strong></div>
        <div class="calc-metric"><span>15% Lump Sum Price</span><strong id="res-lump">—</strong></div>
      </div>
    </div>
    """


def render_faqs(faqs):
    items = "\n".join(
        f"<details class='faq-item'><summary>{q}</summary><p>{a}</p></details>"
        for q, a in faqs
    )
    return f"<div class='faq-list'>{items}</div>"


def normalize_seo(title, desc):
    if len(title) > 60:
        title = title[:57].rsplit(" ", 1)[0].rstrip("|-–:,") + "..."
        if len(title) > 60:
            title = title[:60]
    if len(desc) > 155:
        desc = desc[:152].rsplit(" ", 1)[0].rstrip(".,;:") + "..."
    elif len(desc) < 130:
        pad = " Explore updated 2026–2027 plot rates, location map, and booking details at Faisal Towns."
        desc = (desc.rstrip(".") + "." + pad)[:154].rsplit(" ", 1)[0] + "."
    return title, desc

def layout(rel_path, title, description, canonical_slug, body_html, breadcrumbs=None, extra_schemas=None, og_image="assets/images/hero-margalla-boulevard.webp"):
    title, description = normalize_seo(title, description)
    prefix = "../" * rel_path
    canonical = f"{DOMAIN}{canonical_slug}"
    bc_items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": f"{DOMAIN}/"}]
    if breadcrumbs:
        for idx, (label, slug) in enumerate(breadcrumbs, start=2):
            bc_items.append({"@type": "ListItem", "position": idx, "name": label, "item": f"{DOMAIN}{slug}"})

    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "Faisal Town Phase 2 Portal",
            "url": f"{DOMAIN}/",
        },
        {
            "@context": "https://schema.org",
            "@type": "RealEstateAgent",
            "name": "Faisal Town Phase 2 Information & Booking Desk",
            "url": f"{DOMAIN}/",
            "areaServed": "Islamabad & Rawalpindi",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "Faisal Tower, Faisal Town Phase 1, Fateh Jhang Road",
                "addressLocality": "Rawalpindi",
                "addressCountry": "PK",
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": bc_items,
        },
    ]
    if extra_schemas:
        schemas.extend(extra_schemas)

    schema_tags = "\n".join(
        f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>'
        for s in schemas
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{DOMAIN}/{og_image}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">
  <link rel="icon" href="{prefix}favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="{prefix}assets/images/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="192x192" href="{prefix}assets/images/favicon-192x192.png">
  <link rel="apple-touch-icon" sizes="180x180" href="{prefix}assets/images/apple-touch-icon.png">
  <link rel="stylesheet" href="{prefix}assets/css/styles.css">
  {schema_tags}
</head>
<body>
  <a class="skip-link" href="#main-content">Skip to main content</a>
  <div class="topbar">
    <div class="container topbar-inner">
      <span>Faisal Town Phase 2 Islamabad — Thalian Interchange, M-2 Motorway</span>
      <span>Booking &amp; Site Visit: <a href="tel:+923171548205" data-phone-link>+92 317 1548205</a></span>
    </div>
  </div>

  <header class="site-header">
    <div class="container nav-inner">
      <a class="brand" href="{prefix}index.html" aria-label="Faisal Town Phase 2 Home">
        <img src="{prefix}assets/images/logo.webp" alt="Faisal Town Group Logo" width="160" height="48" style="height:44px;width:auto;">
      </a>
      <button id="mobile-nav-toggle" class="mobile-toggle" aria-expanded="false" aria-controls="primary-nav" aria-label="Toggle Menu">☰</button>
      <ul id="primary-nav" class="nav-links">
        <li><a href="{prefix}index.html">Home</a></li>
        <li class="nav-dropdown">
          <a href="{prefix}master-plan/index.html">Sectors ▾</a>
          <ul class="nav-dropdown-menu">
            <li><a href="{prefix}sectors/sector-o-model-block/index.html">Sector O (Model Block)</a></li>
            <li><a href="{prefix}sectors/sector-w-ring-road-block/index.html">Sector W (Ring Road Block)</a></li>
            <li><a href="{prefix}sectors/sector-t/index.html">Sector T</a></li>
            <li><a href="{prefix}sectors/sector-p-caladan/index.html">Sector P (The Caladan)</a></li>
            <li><a href="{prefix}sectors/sector-x-executive/index.html">Sector X (Executive District)</a></li>
            <li><a href="{prefix}sectors/n-block/index.html">N Block</a></li>
            <li><a href="{prefix}sectors/k-block/index.html">K Block</a></li>
            <li><a href="{prefix}sectors/overseas-enclave/index.html">Overseas Enclave</a></li>
            <li><a href="{prefix}sectors/commercial-plots/index.html">Commercial Plots (B+G+6)</a></li>
          </ul>
        </li>
        <li><a href="{prefix}payment-plan/index.html">Payment Plan</a></li>
        <li><a href="{prefix}location/index.html">Location Map</a></li>
        <li><a href="{prefix}master-plan/index.html">Master Plan</a></li>
        <li><a href="{prefix}noc/index.html">NOC Status</a></li>
        <li><a href="{prefix}blog/index.html">Updates</a></li>
        <li><a class="nav-cta" href="{prefix}contact/index.html">Book Site Visit</a></li>
      </ul>
    </div>
  </header>

  <main id="main-content">
    {body_html}
  </main>

  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <h4>Faisal Town Phase 2</h4>
          <p>Independent real estate information &amp; booking guide for Faisal Town Phase 2 Islamabad — developed by Zedem International (Pvt.) Ltd. near Thalian Interchange, M-2 Motorway.</p>
          <p><strong>Email:</strong> <a href="mailto:info@faisaltowns.com" data-email-link>info@faisaltowns.com</a><br>
          <strong>Phone:</strong> <a href="tel:+923171548205" data-phone-link>+92 317 1548205</a></p>
        </div>
        <div>
          <h4>Quick Links</h4>
          <ul>
            <li><a href="{prefix}payment-plan/index.html">Payment Plan 2026–2027</a></li>
            <li><a href="{prefix}location/index.html">Location &amp; Connectivity</a></li>
            <li><a href="{prefix}master-plan/index.html">Master Plan &amp; Map</a></li>
            <li><a href="{prefix}noc/index.html">NOC &amp; Legal Status</a></li>
            <li><a href="{prefix}about/index.html">About Zedem International</a></li>
          </ul>
        </div>
        <div>
          <h4>Popular Sectors</h4>
          <ul>
            <li><a href="{prefix}sectors/sector-o-model-block/index.html">Sector O (Model Block)</a></li>
            <li><a href="{prefix}sectors/sector-w-ring-road-block/index.html">Sector W (Ring Road)</a></li>
            <li><a href="{prefix}sectors/sector-p-caladan/index.html">Sector P (The Caladan)</a></li>
            <li><a href="{prefix}sectors/overseas-enclave/index.html">Overseas Enclave</a></li>
            <li><a href="{prefix}sectors/commercial-plots/index.html">Commercial Plots</a></li>
          </ul>
        </div>
        <div>
          <h4>Resources &amp; Guides</h4>
          <ul>
            <li><a href="{prefix}assets/pdfs/faisal-town-phase-2-payment-plan-2026-2027.pdf" download>Payment Plan PDF</a></li>
            <li><a href="{prefix}assets/pdfs/faisal-town-phase-2-master-plan-overview.pdf" download>Master Plan PDF</a></li>
            <li><a href="{prefix}blog/how-to-verify-faisal-town-phase-2-plot-file/index.html">File Verification Guide</a></li>
            <li><a href="{prefix}blog/development-update-december-2026/index.html">Dec 2026 Development Update</a></li>
            <li><a href="{prefix}contact/index.html">Contact Desk</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© 2026 Faisal Town Phase 2 Portal. All rights reserved.</span>
        <span>Updated: December 24, 2026</span>
      </div>
    </div>
  </footer>

  <a class="wa-float" href="https://wa.me/923171548205" data-wa-link target="_blank" rel="noopener">WhatsApp Desk</a>
  <script src="{prefix}assets/js/site-config.js" defer></script>
  <script src="{prefix}assets/js/main.js" defer></script>
</body>
</html>
"""


def write_page(slug_path, html):
    full_path = os.path.join(ROOT, slug_path.lstrip("/"))
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(html)


def faq_schema(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in faqs
        ],
    }


def build_all():
    urls = []

    # 1. HOMEPAGE
    home_faqs = [
        ("What is the current price of a 5.56 Marla plot in Faisal Town Phase 2?", "Under the revised November 2026 payment plan for Model Block (Sectors O, Q, R, T), Sector W, and K Block, a 5.56 Marla plot costs PKR 3,995,000 on installments (PKR 1,475,000 down payment and PKR 60,000 monthly for 42 months) or PKR 3,380,000 with the 15% lump-sum discount."),
        ("Where is Faisal Town Phase 2 located?", "Faisal Town Phase 2 is located directly on the Lahore-Islamabad M-2 Motorway at Thalian Interchange, with rapid connectivity to Rawalpindi Ring Road, Chakri Road, and New Islamabad International Airport."),
        ("Who is the developer of Faisal Town Phase 2?", "The project is developed by Zedem International (Pvt.) Ltd., led by Chaudhry Abdul Majeed, known for delivering Faisal Town F-18, Faisal Hills, Faisal Margalla City, and Faisal Residencia."),
        ("Are development charges included in the Faisal Town Phase 2 payment plan?", "Yes, all quoted residential and commercial plot prices in the revised 2026 payment plan include development charges."),
        ("Is there a discount on lump-sum payment?", "Yes, buyers receive a flat 15% special discount on full lump-sum payment at the time of booking."),
    ]

    sectors_cards = [
        ("Sector O (Model Block)", "Flagship residential & B+G+6 commercial hub with fast-track development.", "sectors/sector-o-model-block/index.html", "Most Popular"),
        ("Sector W (Ring Road Block)", "Direct proximity to Rawalpindi Ring Road and M-2 Motorway.", "sectors/sector-w-ring-road-block/index.html", "High ROI"),
        ("Sector P (The Caladan)", "Discounted launch rates starting at PKR 25,000 registration.", "sectors/sector-p-caladan/index.html", "New Launch"),
        ("Sector T", "Prime Model Block extension near Thalian Interchange.", "sectors/sector-t/index.html", "Model Block"),
        ("Sector X (Executive District)", "Adjacent to Overseas Enclave with wide boulevards.", "sectors/sector-x-executive/index.html", "Executive"),
        ("Overseas Enclave", "Dedicated international-standard gated block for overseas Pakistanis.", "sectors/overseas-enclave/index.html", "Overseas"),
        ("N Block", "Connected via 365ft Main Boulevard near the Central Business District.", "sectors/n-block/index.html", "Central"),
        ("K Block", "Affordable 5.56 Marla to 2 Kanal plots on 42 monthly installments.", "sectors/k-block/index.html", "Residential"),
        ("Commercial Plots (B+G+6)", "Gateway & 350ft Main Boulevard high-rise commercial plots.", "sectors/commercial-plots/index.html", "Commercial"),
    ]
    cards_html = "\n".join(
        f"""<article class="card">
          <span class="card-tag">{tag}</span>
          <h3>{name}</h3>
          <p>{desc}</p>
          <a href="{href}">Explore {name} →</a>
        </article>"""
        for name, desc, href, tag in sectors_cards
    )

    home_body = f"""
    <section class="hero">
      <div class="container hero-grid">
        <div>
          <span class="eyebrow">Updated December 2026 • Zedem International</span>
          <h1>Faisal Town Phase 2 Islamabad — Payment Plan, Location &amp; Master Plan</h1>
          <p class="lead">Located at Thalian Interchange on the M-2 Motorway with direct access to Rawalpindi Ring Road and New Islamabad International Airport. Explore verified 2026–2027 plot rates, sector guides, and downloadable PDFs.</p>
          <div class="hero-actions">
            <a class="btn btn-gold" href="payment-plan/index.html">View 2026 Payment Plan</a>
            <a class="btn btn-outline-light" href="assets/pdfs/faisal-town-phase-2-payment-plan-2026-2027.pdf" download>Download Rate Sheet PDF</a>
          </div>
          <div class="hero-stats">
            <div><span class="stat-val">80,000+ Kanals</span><span class="stat-lbl">Total Master-Planned Land</span></div>
            <div><span class="stat-val">15% Discount</span><span class="stat-lbl">On Lump-Sum Booking</span></div>
            <div><span class="stat-val">42 Months</span><span class="stat-lbl">Easy Installment Schedule</span></div>
          </div>
        </div>
        <div class="hero-media">
          <img src="assets/images/hero-margalla-boulevard.webp" alt="Faisal Town Phase 2 Islamabad landscaped main boulevard with Margalla Hills view" width="1280" height="720" loading="eager">
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">Revised November 2026 Rates</span>
          <h2>Faisal Town Phase 2 Payment Plan 2026–2027</h2>
          <p>All residential plot prices include development charges. Below are the updated rates for Model Block (Sectors O, Q, R, T), Sector W, and K Block.</p>
        </div>
        {render_table(STANDARD_RATES)}
        <div style="margin-top:2rem;">
          {render_calc()}
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">Sectors &amp; Blocks Directory</span>
          <h2>Explore All Sectors in Faisal Town Phase 2</h2>
          <p>Each sector is designed with 40ft minimum internal streets, underground utilities, parks, and direct access to the 350ft–365ft Main Boulevard.</p>
        </div>
        <div class="grid-3">
          {cards_html}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container grid-2" style="align-items:center;">
        <div>
          <span class="eyebrow">Prime Connectivity</span>
          <h2>Location Map — Thalian Interchange &amp; Ring Road</h2>
          <p>Situated parallel to the Lahore–Islamabad M-2 Motorway, Faisal Town Phase 2 connects effortlessly to Islamabad, Rawalpindi, Chakri Road, and the New Islamabad International Airport.</p>
          <ul>
            <li><strong>Thalian Interchange (M-2):</strong> 2–3 minutes direct access</li>
            <li><strong>New Islamabad International Airport:</strong> 8–10 minutes drive</li>
            <li><strong>Rawalpindi Ring Road:</strong> Direct interchange connectivity</li>
            <li><strong>Capital Smart City &amp; Top City-1:</strong> 5–12 minutes nearby</li>
          </ul>
          <a class="btn btn-primary" href="location/index.html">Open Interactive Location Guide</a>
        </div>
        <div class="card" style="padding:0.75rem;">
          <img src="assets/images/location-thalian-map.webp" alt="Faisal Town Phase 2 location connectivity map near Thalian Interchange and M-2 Motorway" width="1280" height="720" loading="lazy">
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container grid-2" style="align-items:center;">
        <div class="card" style="padding:0.75rem;">
          <img src="assets/images/master-plan-map.webp" alt="Faisal Town Phase 2 master plan aerial layout of sectors A to X" width="1280" height="720" loading="lazy">
        </div>
        <div>
          <span class="eyebrow">80,000 to 200,000 Kanals Vision</span>
          <h2>Master Plan &amp; World-Class Amenities</h2>
          <p>Planned across Sectors A through X, the master plan integrates residential enclaves, a Central Business District (CBD), Education City, Sports City, and a Grand Central Mosque.</p>
          <ul>
            <li><strong>100% Underground Utilities:</strong> Electricity, water, and gas networks</li>
            <li><strong>24/7 Gated Security:</strong> CCTV surveillance &amp; access control</li>
            <li><strong>Education &amp; Sports Cities:</strong> Dedicated campuses &amp; cricket stadium</li>
            <li><strong>Commercial Zones:</strong> B+G+6 high-rise approved commercial plots</li>
          </ul>
          <div style="display:flex;gap:0.75rem;flex-wrap:wrap;">
            <a class="btn btn-primary" href="master-plan/index.html">View Full Master Plan</a>
            <a class="btn btn-outline" href="assets/pdfs/faisal-town-2-official-master-plan.pdf" download>Download Official Master Plan PDF (11 MB)</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container grid-2" style="align-items:center;">
        <div>
          <span class="eyebrow">High-Rise Investment</span>
          <h2>Commercial Plots &amp; 350ft Main Boulevard</h2>
          <p>Approved for Basement + Ground + 6 Floors (B+G+6), Faisal Town Phase 2 commercial zones offer Gateway Commercials and 350ft Main Boulevard plots on 48 monthly installments.</p>
          <a class="btn btn-primary" href="sectors/commercial-plots/index.html">Explore Commercial Rates</a>
        </div>
        <div class="card" style="padding:0.75rem;">
          <img src="assets/images/commercial-boulevard.webp" alt="Faisal Town Phase 2 350ft commercial boulevard B+G+6 plaza" width="1280" height="720" loading="lazy">
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">Latest Insights</span>
          <h2>Development Updates &amp; Buyer Guides</h2>
        </div>
        <div class="grid-3">
          <article class="card">
            <span class="card-tag gold">Dec 2026 Update</span>
            <h3>December 2026 Development &amp; Earthwork Progress</h3>
            <p>Latest machinery deployment, Sector O &amp; T leveling, and Ring Road connectivity milestones.</p>
            <a href="blog/development-update-december-2026/index.html">Read Update →</a>
          </article>
          <article class="card">
            <span class="card-tag">Comparison</span>
            <h3>Faisal Town Phase 2 vs Capital Smart City</h3>
            <p>Side-by-side comparison of location, payment plans, developer track record, and ROI potential.</p>
            <a href="blog/faisal-town-phase-2-vs-capital-smart-city/index.html">Read Comparison →</a>
          </article>
          <article class="card">
            <span class="card-tag">Buyer Guide</span>
            <h3>How to Verify Your Plot File Before Buying</h3>
            <p>Step-by-step verification checklist at Zedem International head office and member portal.</p>
            <a href="blog/how-to-verify-faisal-town-phase-2-plot-file/index.html">Read Guide →</a>
          </article>
        </div>
      </div>
    </section>

    {expand_home_extra()}

    <section class="section">
      <div class="container">
        <div class="section-header">
          <span class="eyebrow">Common Questions</span>
          <h2>Faisal Town Phase 2 FAQs</h2>
        </div>
        {render_faqs(home_faqs)}
      </div>
    </section>
    """

    write_page(
        "index.html",
        layout(
            0,
            "Faisal Town Phase 2 | Payment Plan 2026–2027 & Map",
            "Explore Faisal Town Phase 2 Islamabad updated payment plan 2026–2027, interactive installment calculator, Thalian Interchange location map, NOC status, and sector guides.",
            "/",
            home_body,
            extra_schemas=[faq_schema(home_faqs)],
        ),
    )
    urls.append(("/", "1.0", "daily"))

    # 2. CORE PILLAR PAGES
    pp_faqs = [
        ("What is the down payment for a 5.56 Marla plot?", "The down payment for a 5.56 Marla plot in Model Block, Sector W, and K Block is PKR 1,475,000, followed by 42 monthly installments of PKR 60,000."),
        ("How much do I save with lump-sum payment?", "Paying the full amount in lump sum gives a flat 15% discount — saving PKR 615,000 on a 5.56 Marla plot and PKR 1,900,000 on a 1 Kanal plot."),
    ]
    pp_body = f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumbs"><a href="../index.html">Home</a> / Payment Plan 2026–2027</div>
        <h1>Faisal Town Phase 2 Payment Plan 2026–2027</h1>
        <p>Complete revised residential and commercial installment schedules effective November 2, 2026, including 15% lump-sum discount and prime location charges.</p>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <div class="callout">
          <strong>Download Official Rate Sheet:</strong> Need an offline copy for family or overseas investors? <a href="../assets/pdfs/faisal-town-phase-2-payment-plan-2026-2027.pdf" download><strong>Download Payment Plan PDF →</strong></a>
        </div>
        {render_calc()}
        <h2 style="margin-top:3rem;">1. Model Block (Sectors O, Q, R, T), Sector W &amp; K Block</h2>
        {render_table(STANDARD_RATES)}
        <h2 style="margin-top:3rem;">2. Sector P (The Caladan) Discounted Launch Rates</h2>
        {render_table(SECTOR_P_RATES)}
        <h2 style="margin-top:3rem;">3. Commercial Plots (B+G+6 Approved)</h2>
        {render_table(COMMERCIAL_RATES, col1="Commercial Category")}
        <h2 style="margin-top:3rem;">Official Sector Payment Plan Sheets</h2>
        <div class="grid-3">
          <div class="card" style="padding:0.75rem;"><img src="../assets/images/plans/sector-o-model-block.webp" alt="Faisal Town Phase 2 Sector O Model Block Official Payment Plan" loading="lazy"><p style="margin:0.6rem 0 0;font-weight:600;">Sector O (Model Block)</p></div>
          <div class="card" style="padding:0.75rem;"><img src="../assets/images/plans/sector-w.webp" alt="Faisal Town Phase 2 Sector W Ring Road Block Payment Plan" loading="lazy"><p style="margin:0.6rem 0 0;font-weight:600;">Sector W (Ring Road Block)</p></div>
          <div class="card" style="padding:0.75rem;"><img src="../assets/images/plans/sector-p.webp" alt="Faisal Town Phase 2 Sector P The Caladan Payment Plan" loading="lazy"><p style="margin:0.6rem 0 0;font-weight:600;">Sector P (The Caladan)</p></div>
          <div class="card" style="padding:0.75rem;"><img src="../assets/images/plans/sector-t.webp" alt="Faisal Town Phase 2 Sector T Payment Plan" loading="lazy"><p style="margin:0.6rem 0 0;font-weight:600;">Sector T</p></div>
          <div class="card" style="padding:0.75rem;"><img src="../assets/images/plans/n-block-payment-plan.webp" alt="Faisal Town Phase 2 N Block Payment Plan" loading="lazy"><p style="margin:0.6rem 0 0;font-weight:600;">N Block</p></div>
        </div>
        {expand_payment_plan_extra()}
        <h2 style="margin-top:3rem;">Payment Plan FAQs</h2>
        {render_faqs(pp_faqs)}
      </div>
    </section>
    """
    write_page(
        "payment-plan/index.html",
        layout(
            1,
            "Faisal Town Phase 2 Payment Plan 2026–2027 | Rates",
            "Updated Faisal Town Phase 2 payment plan 2026–2027 for Model Block, Sector W, Sector P, K Block, and Commercial plots with interactive calculator and PDF download.",
            "/payment-plan/",
            pp_body,
            breadcrumbs=[("Payment Plan", "/payment-plan/")],
            extra_schemas=[faq_schema(pp_faqs)],
        ),
    )
    urls.append(("/payment-plan/", "0.95", "weekly"))

    # Location Page
    loc_body = f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumbs"><a href="../index.html">Home</a> / Location Map</div>
        <h1>Faisal Town Phase 2 Location Map &amp; Connectivity</h1>
        <p>Strategically positioned at Thalian Interchange on the M-2 Motorway with direct access to Rawalpindi Ring Road, Chakri Road, and Islamabad International Airport.</p>
      </div>
    </section>
    <section class="section">
      <div class="container grid-2" style="align-items:center;">
        <div>
          <h2>Why the Location Drives Long-Term Value</h2>
          <p>Location is the single strongest growth driver in Islamabad–Rawalpindi real estate. Faisal Town Phase 2 sits directly along the M-2 Motorway corridor and connects to the upcoming Rawalpindi Ring Road, cutting commute times to Zero Point and Saddar.</p>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Landmark / Route</th><th>Estimated Drive</th></tr></thead>
              <tbody>
                <tr><td>Thalian Interchange (M-2 Motorway)</td><td>2 – 3 Minutes</td></tr>
                <tr><td>New Islamabad International Airport</td><td>8 – 10 Minutes</td></tr>
                <tr><td>Rawalpindi Ring Road Interchange</td><td>Direct Access</td></tr>
                <tr><td>Capital Smart City / Top City-1</td><td>5 – 12 Minutes</td></tr>
                <tr><td>Srinagar Highway / Zero Point Islamabad</td><td>22 – 28 Minutes</td></tr>
              </tbody>
            </table>
          </div>
        </div>
        <div class="card" style="padding:0.75rem;">
          <img src="../assets/images/location-thalian-map.webp" alt="Faisal Town Phase 2 Thalian Interchange location map" width="1280" height="720">
        </div>
      </div>
      <div class="container" style="margin-top:3rem;">
        <h2>Interactive Map — Thalian Interchange, Islamabad</h2>
        <div class="table-wrap" style="height:400px;">
          <iframe title="Faisal Town Phase 2 Location Map" src="https://www.openstreetmap.org/export/embed.html?bbox=72.78%2C33.48%2C72.92%2C33.58&amp;layer=mapnik" style="width:100%;height:100%;border:0;" loading="lazy"></iframe>
        </div>
      </div>
    </section>
    {expand_location_extra()}
    {shared_investor_guide_block('../')}
    """
    write_page(
        "location/index.html",
        layout(
            1,
            "Faisal Town Phase 2 Location Map | Thalian & M-2",
            "Explore Faisal Town Phase 2 location map near Thalian Interchange on M-2 Motorway, Rawalpindi Ring Road, Chakri Road, and Islamabad International Airport.",
            "/location/",
            loc_body,
            breadcrumbs=[("Location Map", "/location/")],
            og_image="assets/images/location-thalian-map.webp",
        ),
    )
    urls.append(("/location/", "0.9", "monthly"))

    # Master Plan Page
    mp_body = f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumbs"><a href="../index.html">Home</a> / Master Plan</div>
        <h1>Faisal Town Phase 2 Master Plan (Sectors A to X)</h1>
        <p>Spanning 80,000+ Kanals (expandable to 200,000 Kanals), engineered by top urban planners with 350ft–365ft boulevards, underground utilities, and dedicated civic zones.</p>
      </div>
    </section>
    <section class="section">
      <div class="container grid-2" style="align-items:center;">
        <div class="card" style="padding:0.75rem;">
          <img src="../assets/images/master-plan-map.webp" alt="Faisal Town Phase 2 master plan aerial visualization" width="1280" height="720">
        </div>
        <div>
          <h2>Master Plan Breakdown</h2>
          <p>The society is divided into well-planned residential sectors, commercial markaz zones, an Overseas Enclave, Education City, and Sports City.</p>
          <ul>
            <li><strong>Road Network:</strong> 350ft–365ft Main Boulevard, 120ft–180ft avenues, 40ft minimum streets.</li>
            <li><strong>Utilities:</strong> 100% underground electricity, water supply, and sewerage.</li>
            <li><strong>Green Coverage:</strong> Dedicated parks, jogging tracks, and green belts in every sector.</li>
          </ul>
          <div style="display:flex;gap:0.75rem;flex-wrap:wrap;">
            <a class="btn btn-primary" href="../assets/pdfs/faisal-town-2-official-master-plan.pdf" download>Download Official Master Plan PDF (11 MB)</a>
            <a class="btn btn-outline" href="../assets/pdfs/faisal-town-phase-2-master-plan-overview.pdf" download>Quick Overview PDF</a>
          </div>
        </div>
      </div>
    </section>
    {expand_master_plan_extra()}
    {shared_investor_guide_block('../')}
    """
    write_page(
        "master-plan/index.html",
        layout(
            1,
            "Faisal Town Phase 2 Master Plan | Sectors A–X & PDF",
            "View Faisal Town Phase 2 master plan covering 80,000+ Kanals, Sectors A to X, 365ft boulevard, Education City, Sports City, and downloadable PDF.",
            "/master-plan/",
            mp_body,
            breadcrumbs=[("Master Plan", "/master-plan/")],
            og_image="assets/images/master-plan-map.webp",
        ),
    )
    urls.append(("/master-plan/", "0.9", "monthly"))

    # NOC Page
    noc_faqs = [
        ("Which authority has jurisdiction over Faisal Town Phase 2 NOC?", "Faisal Town Phase 2 falls under the jurisdiction of the Rawalpindi Development Authority (RDA) for land near Thalian Interchange and Chakri Road."),
        ("How can buyers verify plot status before investing?", "Always verify your registration number and installment ledger directly via the official Faisal Town Community Portal or Zedem International head office in Faisal Town F-18."),
    ]
    noc_body = f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumbs"><a href="../index.html">Home</a> / NOC Status</div>
        <h1>Faisal Town Phase 2 NOC &amp; Legal Verification Guide</h1>
        <p>Transparent overview of RDA jurisdiction, land acquisition, and how buyers can verify plot files safely before making any payment.</p>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <h2>Regulatory Jurisdiction &amp; Developer Track Record</h2>
        <p>Faisal Town Phase 2 falls under the Rawalpindi Development Authority (RDA) jurisdiction. Zedem International (Pvt.) Ltd. has a strong track record of securing approvals and delivering possession on time across Faisal Town F-18, Faisal Hills, and Faisal Margalla City.</p>
        <div class="callout">
          <strong>Buyer Safety Checklist:</strong> Never pay cash to unverified individuals. Always issue pay orders/cross-cheques in favor of the official company account and verify receipts on the member portal.
        </div>
        {expand_noc_extra()}
        {shared_investor_guide_block('../')}
        <h2>NOC &amp; Legal FAQs</h2>
        {render_faqs(noc_faqs)}
      </div>
    </section>
    """
    write_page(
        "noc/index.html",
        layout(
            1,
            "Faisal Town Phase 2 NOC Status 2026 | RDA Guide",
            "Check Faisal Town Phase 2 NOC status, RDA jurisdiction details, and step-by-step plot file verification checklist for safe real estate investment.",
            "/noc/",
            noc_body,
            breadcrumbs=[("NOC Status", "/noc/")],
            extra_schemas=[faq_schema(noc_faqs)],
        ),
    )
    urls.append(("/noc/", "0.85", "monthly"))

    # About Page
    about_body = f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumbs"><a href="../index.html">Home</a> / About Developer</div>
        <h1>About Zedem International &amp; Chaudhry Abdul Majeed</h1>
        <p>Discover the developer behind Faisal Town Phase 2 and their delivered portfolio across Islamabad and Rawalpindi.</p>
      </div>
    </section>
    <section class="section">
      <div class="container grid-2">
        <div class="card">
          <h3>Chaudhry Abdul Majeed — Leadership</h3>
          <p>With decades of experience in Islamabad's real estate sector, Chaudhry Abdul Majeed has earned a reputation for timely delivery, transparent balloting, and rapid on-ground infrastructure development.</p>
        </div>
        <div class="card">
          <h3>Delivered Flagship Projects</h3>
          <ul>
            <li><strong>Faisal Town (Phase 1 / F-18):</strong> Fully developed &amp; inhabited</li>
            <li><strong>Faisal Hills (Taxila / B-17):</strong> Rapidly growing residential hub</li>
            <li><strong>Faisal Margalla City (FMC):</strong> Scenic foothills community</li>
            <li><strong>Faisal Residencia (E-17):</strong> Modern residential enclave</li>
          </ul>
        </div>
      </div>
    </section>
    {expand_about_extra()}
    {shared_investor_guide_block('../')}
    """
    write_page(
        "about/index.html",
        layout(
            1,
            "About Zedem International | Faisal Town Phase 2",
            "Learn about Zedem International (Pvt.) Ltd. and Chaudhry Abdul Majeed, the developers of Faisal Town Phase 2, Faisal Hills, and Faisal Town F-18.",
            "/about/",
            about_body,
            breadcrumbs=[("About", "/about/")],
        ),
    )
    urls.append(("/about/", "0.75", "monthly"))

    # Contact Page
    contact_body = f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumbs"><a href="../index.html">Home</a> / Contact</div>
        <h1>Contact &amp; Book a Site Visit</h1>
        <p>Request the latest plot availability, schedule a guided site tour at Thalian Interchange, or verify installment details with our desk.</p>
      </div>
    </section>
    <section class="section">
      <div class="container grid-2">
        <div class="calc-box">
          <h2>Request Call Back / Site Visit</h2>
          <form id="site-visit-form" style="display:grid;gap:1rem;">
            <div class="form-group"><label for="vf-name">Full Name</label><input id="vf-name" type="text" required placeholder="Your name"></div>
            <div class="form-group"><label for="vf-phone">Phone / WhatsApp</label><input id="vf-phone" type="tel" required placeholder="+92 3XX XXXXXXX"></div>
            <div class="form-group">
              <label for="vf-interest">Interested In</label>
              <select id="vf-interest">
                <option>5.56 Marla Residential</option>
                <option>8 Marla / 10.89 Marla Residential</option>
                <option>1 Kanal / 2 Kanal Residential</option>
                <option>Commercial Plot (B+G+6)</option>
                <option>Overseas Enclave</option>
              </select>
            </div>
            <div class="form-group"><label for="vf-note">Message</label><textarea id="vf-note" rows="3" placeholder="Preferred sector or questions..."></textarea></div>
            <button class="btn btn-primary" type="submit">Send via WhatsApp Desk</button>
            <p id="vf-status" style="margin:0;font-weight:600;color:var(--emerald-800);"></p>
          </form>
        </div>
        <div class="card">
          <h2>Direct Marketing Desk</h2>
          <p><strong>Phone / WhatsApp:</strong> <a href="tel:+923171548205" data-phone-link>+92 317 1548205</a></p>
          <p><strong>Email:</strong> <a href="mailto:info@faisaltowns.com" data-email-link>info@faisaltowns.com</a></p>
          <p><strong>Office Address:</strong> Faisal Tower, Faisal Town Phase 1, Fateh Jhang Road, Rawalpindi</p>
          <p><strong>Office Hours:</strong> Monday – Saturday, 9:30 AM – 6:00 PM</p>
          <a class="btn btn-gold" href="https://wa.me/923171548205" data-wa-link target="_blank" rel="noopener">Chat on WhatsApp Now</a>
        </div>
      </div>
    </section>
    {expand_contact_extra()}
    {shared_investor_guide_block('../')}
    """
    write_page(
        "contact/index.html",
        layout(
            1,
            "Contact Us | Faisal Town Phase 2 Booking & Site Visit Desk",
            "Contact our Faisal Town Phase 2 Islamabad desk for plot bookings, payment plans, site visits, and investment consultation.",
            "/contact/",
            contact_body,
            breadcrumbs=[("Contact", "/contact/")],
        ),
    )
    urls.append(("/contact/", "0.8", "monthly"))

    # 3. DEDICATED SECTOR PAGES (9 Pages)
    sector_pages = [
        ("sector-o-model-block", "Sector O (Model Block)", "Faisal Town Phase 2 Sector O (Model Block) | Rates & Map 2026", "Sector O is the flagship Model Block of Faisal Town Phase 2 featuring rapid on-ground development, wide carpeted boulevards, and B+G+6 commercial zones.", STANDARD_RATES),
        ("sector-w-ring-road-block", "Sector W (Ring Road Block)", "Faisal Town Phase 2 Sector W (Ring Road Block) | Payment Plan 2026", "Sector W (Ring Road Block) sits directly near the Rawalpindi Ring Road and M-2 Motorway, offering 5.56 Marla to 2 Kanal plots on 42 monthly installments.", STANDARD_RATES),
        ("sector-t", "Sector T", "Faisal Town Phase 2 Sector T | Location & Payment Plan 2026", "Sector T forms part of the prime Model Block extension near Thalian Interchange, ideal for both end-users and mid-term capital appreciation.", STANDARD_RATES),
        ("sector-p-caladan", "Sector P (The Caladan)", "Faisal Town Phase 2 Sector P (The Caladan) | Launch Rates 2026", "Sector P (The Caladan) offers discounted launch pricing with a PKR 25,000 registration option and 15% lump-sum discount.", SECTOR_P_RATES),
        ("sector-x-executive", "Sector X (Ring Road Executive District)", "Faisal Town Phase 2 Sector X | Executive District Payment Plan", "Located on the eastern side of the Overseas Enclave near Rawalpindi Ring Road, Sector X delivers modern urban planning and strong long-term value.", STANDARD_RATES),
        ("n-block", "N Block", "Faisal Town Phase 2 N Block | Location & Plot Prices 2026", "Situated right next to Sector O (Model Block) and the Central Business District (CBD), N Block connects via the 365ft Main Boulevard.", STANDARD_RATES),
        ("k-block", "K Block", "Faisal Town Phase 2 K Block | 42-Month Installment Plan 2026", "K Block offers residential plots from 5.56 Marla to 2 Kanal starting at PKR 3,995,000 (PKR 3,380,000 on 15% lump sum).", STANDARD_RATES),
        ("overseas-enclave", "Overseas Enclave", "Faisal Town Phase 2 Overseas Enclave | Overseas Block 2026", "Designed exclusively for overseas Pakistanis, Overseas Enclave features gated security, international-standard infrastructure, schools, and healthcare.", STANDARD_RATES),
        ("commercial-plots", "Commercial Plots (B+G+6)", "Faisal Town Phase 2 Commercial Plots | Gateway & 350ft Boulevard", "High-ROI commercial plots approved for B+G+6 (Basement + Ground + 6 Floors) in Sector O, Gateway Commercial, and the 350ft Main Boulevard.", COMMERCIAL_RATES),
        ("sector-q-block", "Sector Q (Model Block)", "Faisal Town Phase 2 Sector Q | Payment Plan & Location 2026", "Sector Q is an integral part of the Model Block alongside Sectors O, R, and T, offering prime residential plots with 42 monthly installments.", STANDARD_RATES),
        ("sector-r-block", "Sector R (Model Block)", "Faisal Town Phase 2 Sector R | Rates & Master Plan 2026", "Sector R sits inside the Model Block of Faisal Town Phase 2 with direct access to wide boulevards, parks, and central commercial zones.", STANDARD_RATES),
        ("sector-i", "Sector I", "Faisal Town Phase 2 Sector I | Location & Plot Sizes 2026", "Sector I offers peaceful residential living with planned green belts, mosques, and seamless connectivity to the main avenue network.", STANDARD_RATES),
        ("sector-j", "Sector J", "Faisal Town Phase 2 Sector J | Payment Plan & Features 2026", "Sector J provides well-demarcated residential plots from 5.56 Marla to 2 Kanal designed for modern family living.", STANDARD_RATES),
        ("education-city", "Education City", "Faisal Town Phase 2 Education City | Schools, Colleges & Campus", "Dedicated Education City zone featuring international-standard schools, colleges, and a planned medical campus within Faisal Town Phase 2.", STANDARD_RATES),
        ("sports-city", "Sports City", "Faisal Town Phase 2 Sports City | Cricket Stadium & Complex", "Sports City spans a dedicated recreational zone with cricket stadium, football ground, tennis courts, swimming pool, and fitness club.", STANDARD_RATES),
        ("faisal-jewel", "Faisal Jewel", "Faisal Jewel Islamabad | Luxury Apartments & Commercial Suites", "Faisal Jewel is a flagship vertical mixed-use project by Zedem International offering commercial shops and luxury residential apartments.", COMMERCIAL_RATES),
        ("faisal-heights", "Faisal Heights", "Faisal Heights Islamabad | Loft Apartments & Payment Plan 2026", "Faisal Heights features modern loft apartments and residential suites with rapid grey-structure progress in 2026.", COMMERCIAL_RATES),
        ("sector-o-commercial", "Sector O Commercial Plots", "Faisal Town Phase 2 Sector O Commercial | B+G+6 Rates 2026", "Sector O Model Block commercial plots priced at PKR 161,000 per Sq.Yd (Corner PKR 177,000/Sq.Yd) with B+G+6 approval.", COMMERCIAL_RATES),
        ("faisal-town-phase-1", "Faisal Town Phase 1 (F-18)", "Faisal Town Phase 1 F-18 Islamabad | Delivered Project Overview", "Faisal Town Phase 1 (F-18) is Zedem International's flagship delivered and populated housing society near Tarnol Interchange on M-1 Motorway.", STANDARD_RATES),
        ("phase-1-block-b1", "Faisal Town Phase 1 Block B-1", "Faisal Town Phase 1 Block B-1 | Location & Plots", "Block B-1 in Faisal Town Phase 1 offers ready-for-construction residential plots with complete utilities and immediate possession.", STANDARD_RATES),
        ("multi-gardens-phase-2", "Multi Gardens Phase 2", "Multi Gardens Phase 2 Islamabad | Nearby Society Comparison", "Overview of Multi Gardens Phase 2 near Chakri & Thalian Interchange and how it compares with Faisal Town Phase 2.", STANDARD_RATES),
        ("balloting-possession", "Balloting & Possession Schedule", "Faisal Town Phase 2 Balloting & Possession Updates 2026", "Track sector-wise balloting announcements, plot number allotment, and possession timelines in Faisal Town Phase 2.", STANDARD_RATES),
        ("transfer-process", "Plot Transfer & Verification", "Faisal Town Phase 2 Transfer Process & Fee Guide 2026", "Complete guide to biometric file transfer, NDC requirements, and verification at Faisal Tower, Faisal Town Phase 1.", STANDARD_RATES),
        ("srinagar-highway-access", "Srinagar Highway & Ring Road Access", "Faisal Town Phase 2 Srinagar Highway & Ring Road Link 2026", "How the Srinagar Highway extension and Rawalpindi Ring Road connect Faisal Town Phase 2 directly to central Islamabad.", STANDARD_RATES),

    ]

    sector_images = {
        "sector-o-model-block": "assets/images/plans/sector-o-model-block.webp",
        "sector-w-ring-road-block": "assets/images/plans/sector-w.webp",
        "sector-t": "assets/images/plans/sector-t.webp",
        "sector-p-caladan": "assets/images/plans/sector-p.webp",
        "n-block": "assets/images/plans/n-block-payment-plan.webp",
    }

    default_siblings = [
        ("sector-o-model-block", "Sector O (Model Block)"),
        ("sector-w-ring-road-block", "Sector W (Ring Road Block)"),
        ("sector-p-caladan", "Sector P (The Caladan)"),
        ("overseas-enclave", "Overseas Enclave"),
        ("commercial-plots", "Commercial Plots (B+G+6)"),
    ]

    sector_custom = {
        "sector-o-model-block": {
            "location_note": "Positioned at the central heart of Faisal Town Phase 2, Sector O connects directly to the 350ft Main Boulevard, Thalian Interchange, and Chakri Road.",
            "focus_note": "As the flagship Model Block, Sector O leads on-ground earthwork, road carpeting, and early possession readiness, making it the top choice for both end-users and short-to-medium-term investors.",
            "amenities_note": "Sector O Model Block features dedicated B+G+6 commercial zones, landscaped parks, sector mosques, and proximity to the Central Business District (CBD).",
            "invest_note": "Because Sector O is the first block undergoing active ground development, plot demand and resale liquidity here consistently outpace other sectors.",
            "siblings": [("sector-q-block", "Sector Q (Model Block)"), ("sector-r-block", "Sector R (Model Block)"), ("sector-t", "Sector T"), ("sector-o-commercial", "Sector O Commercial Plots")],
        },
        "sector-w-ring-road-block": {
            "location_note": "Also widely searched as the Ring Road Block, Sector W sits directly adjacent to the Rawalpindi Ring Road corridor and M-2 Motorway.",
            "focus_note": "Sector W bridges Rawalpindi Ring Road connectivity with affordable 42-month residential installments, attracting commuters from both Rawalpindi and Islamabad.",
            "amenities_note": "Residents of Sector W benefit from wide sector avenues, underground utilities, green belts, and fast access to commercial hubs along the Ring Road corridor.",
            "invest_note": "Once Rawalpindi Ring Road becomes fully operational, Sector W is positioned for rapid capital appreciation due to its direct interchange proximity.",
            "siblings": [("sector-t", "Sector T"), ("sector-x-executive", "Sector X (Executive District)"), ("sector-o-model-block", "Sector O (Model Block)"), ("srinagar-highway-access", "Srinagar Highway & Ring Road Access")],
        },
        "sector-p-caladan": {
            "location_note": "Sector P (The Caladan) enjoys seamless internal connectivity via Faisal Town Phase 2's primary boulevard network near Thalian Interchange.",
            "focus_note": "Launched with an accessible PKR 25,000 registration option and discounted launch pricing, Sector P (The Caladan) appeals to investors seeking fresh booking inventory.",
            "amenities_note": "The Caladan Block P is planned with modern urban parks, underground utilities, community centers, and dedicated commercial convenience areas.",
            "invest_note": "Fresh launch rates and a 15% lump-sum discount give Sector P buyers strong entry-level value before subsequent price revisions.",
            "siblings": [("sector-o-model-block", "Sector O (Model Block)"), ("sector-w-ring-road-block", "Sector W (Ring Road Block)"), ("n-block", "N Block"), ("k-block", "K Block")],
        },
    }

    for slug, name, seo_title, intro, rates in sector_pages:
        plan_img = sector_images.get(slug)
        custom = sector_custom.get(slug, {
            "location_note": f"{name} connects smoothly to the M-2 Motorway, Thalian Interchange, Chakri Road, and the Rawalpindi Ring Road network.",
            "focus_note": f"{name} is an integral part of the Faisal Town Phase 2 master plan, offering structured residential and investment options backed by Zedem International.",
            "amenities_note": f"Every street in {name} is planned with underground electricity, water, gas, landscaped parks, and 24/7 gated security.",
            "invest_note": f"With development charges included and a 15% lump-sum discount available, {name} offers a transparent entry point into Islamabad's fastest-growing M-2 corridor.",
            "siblings": [s for s in default_siblings if s[0] != slug][:4],
        })
        s_body, s_faqs = build_rich_sector_body(slug, name, intro, rates, plan_img, custom)
        write_page(
            f"sectors/{slug}/index.html",
            layout(
                2,
                seo_title,
                intro,
                f"/sectors/{slug}/",
                s_body,
                breadcrumbs=[("Sectors", "/master-plan/"), (name, f"/sectors/{slug}/")],
                extra_schemas=[faq_schema(s_faqs)],
            ),
        )
        urls.append((f"/sectors/{slug}/", "0.85", "weekly"))

    # 4. BLOG HUB + 6 HIGH-INTENT ARTICLES
    blog_posts = [
        (
            "development-update-december-2026",
            "Faisal Town Phase 2 Development Update — December 2026",
            "Latest December 2026 ground development report for Faisal Town Phase 2: Sector O earthwork, boulevard carpeting, and Ring Road access progress.",
            "Dec 24, 2026",
            "<p>On-ground machinery deployment in Faisal Town Phase 2 continues at a steady pace throughout December 2026. Earthwork and road leveling in Sector O (Model Block) and Sector T have reached advanced stages, while main boulevard grading links directly toward Thalian Interchange.</p><h2>Key Milestones This Month</h2><ul><li>Compaction and sub-base preparation on primary avenues in Model Block.</li><li>Boundary demarcation and security checkposts operational near M-2 access.</li><li>Drainage and underground utility trenching expanding across early sectors.</li></ul>",
        ),
        (
            "faisal-town-phase-2-vs-capital-smart-city",
            "Faisal Town Phase 2 vs Capital Smart City (2026 Comparison)",
            "Detailed comparison of Faisal Town Phase 2 and Capital Smart City: location, plot prices, development speed, and investment ROI.",
            "Dec 20, 2026",
            "<p>Both projects sit along the M-2 Motorway corridor, making them top choices for twin-city investors. However, Faisal Town Phase 2 offers closer proximity to Thalian Interchange and Islamabad International Airport, with inclusive development charges on new bookings.</p><h2>Quick Comparison</h2><ul><li><strong>Developer:</strong> Zedem International (FT-2) vs Habib Rafiq &amp; FDHL (CSC).</li><li><strong>Access:</strong> Direct Thalian Interchange vs dedicated M-2 Smart Interchange.</li><li><strong>Entry Price:</strong> Competitive 5.56 Marla installment plans with 15% lump-sum discount.</li></ul>",
        ),
        (
            "faisal-town-phase-2-vs-top-city-1",
            "Faisal Town Phase 2 vs Top City-1: Which Offers Better ROI?",
            "Compare Faisal Town Phase 2 and Top City-1 Islamabad on pricing, possession timeline, airport proximity, and rental yield.",
            "Dec 18, 2026",
            "<p>Top City-1 is a mature, populated society near the airport, whereas Faisal Town Phase 2 offers early-stage capital appreciation at significantly lower entry prices with flexible 42-month installments.</p>",
        ),
        (
            "how-to-verify-faisal-town-phase-2-plot-file",
            "How to Verify Your Faisal Town Phase 2 Plot File Safely",
            "Step-by-step guide to verifying Faisal Town Phase 2 registration numbers, payment receipts, and transfer documents.",
            "Dec 15, 2026",
            "<p>Before purchasing a resale file or booking a new plot, always verify the registration number through the official Faisal Town Member Portal or in person at Zedem International's head office.</p><h2>3-Step Verification</h2><ol><li>Check original allotment/registration letter and CNIC matching.</li><li>Verify paid installment ledger on the official portal.</li><li>Complete biometric transfer at the official transfer office.</li></ol>",
        ),
        (
            "rawalpindi-ring-road-impact-on-faisal-town-2",
            "How Rawalpindi Ring Road Boosts Faisal Town Phase 2 Value",
            "Analysis of how the Rawalpindi Ring Road project impacts connectivity, commute times, and plot prices in Faisal Town Phase 2.",
            "Dec 10, 2026",
            "<p>The Rawalpindi Ring Road connects Thalian Interchange directly to Chakri Road, Adiala Road, and GT Road (N-5), dramatically reducing travel time to central Rawalpindi and boosting commercial footfall in Sector W and Sector O.</p>",
        ),
        (
            "overseas-pakistani-booking-guide",
            "Overseas Pakistani Booking Guide for Faisal Town Phase 2",
            "Complete guide for overseas Pakistanis on booking plots in Overseas Enclave, required documents, and 15% lump-sum savings.",
            "Dec 05, 2026",
            "<p>Overseas Pakistanis can book residential or commercial plots remotely using NICOP, passport copy, nominee CNIC, and bank wire transfers directly to the company's designated account, taking advantage of the 15% lump-sum discount.</p>",
        ),
    ]

    pub_file = os.path.join(os.path.dirname(__file__), "published_posts.json")
    drip_posts = []
    if os.path.exists(pub_file):
        with open(pub_file, "r", encoding="utf-8") as pf:
            for item in json.load(pf):
                drip_posts.append((
                    item["slug"],
                    item["title"],
                    item["desc"],
                    item.get("published_date", "Dec 24, 2026"),
                    item.get("category", "Updates"),
                    item["content_html"],
                    item.get("image", "assets/images/hero-margalla-boulevard.webp"),
                ))

    starter_tagged = [(s, t, d, dt, "Featured Guides", c, "assets/images/hero-margalla-boulevard.webp") for s, t, d, dt, c in blog_posts]
    all_posts = drip_posts + starter_tagged

    blog_cards = "\n".join(
        f"""<article class="card" data-blog-cat="{cat}">
          <img src="../{img}" alt="{ttl}" loading="lazy" style="border-radius:8px;margin-bottom:0.85rem;aspect-ratio:16/9;object-fit:cover;">
          <span class="card-tag">{cat} • {dt}</span>
          <h3>{ttl}</h3>
          <p>{desc}</p>
          <a href="{slug}/index.html">Read Article →</a>
        </article>"""
        for slug, ttl, desc, dt, cat, _, img in all_posts
    )

    blog_hub_body = f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumbs"><a href="../index.html">Home</a> / Updates &amp; Guides</div>
        <h1>Faisal Town Phase 2 Updates, Comparisons &amp; Guides ({len(all_posts)} Articles)</h1>
        <p>Explore {len(all_posts)} detailed articles covering society comparisons, motorway routes, plot ROI guides, and monthly development updates.</p>
      </div>
    </section>
    <section class="section">
      <div class="container" style="margin-bottom:1.75rem;display:flex;gap:0.65rem;flex-wrap:wrap;">
        <button class="btn btn-primary" type="button" data-blog-filter="all">All ({len(all_posts)})</button>
        <button class="btn btn-outline" type="button" data-blog-filter="Featured Guides">Featured</button>
        <button class="btn btn-outline" type="button" data-blog-filter="Comparisons">Comparisons</button>
        <button class="btn btn-outline" type="button" data-blog-filter="Routes & Access">Routes &amp; Access</button>
        <button class="btn btn-outline" type="button" data-blog-filter="Plot & ROI Guides">Plot &amp; ROI Guides</button>
        <button class="btn btn-outline" type="button" data-blog-filter="Development Updates">Development Updates</button>
      </div>
      <div class="container grid-3">
        {blog_cards}
      </div>
    </section>
    {shared_investor_guide_block('../')}
    """
    write_page(
        "blog/index.html",
        layout(
            1,
            "Faisal Town Phase 2 Blog | Updates & Guides 2026",
            "Read the latest Faisal Town Phase 2 development updates, society comparisons, NOC news, and buyer guides.",
            "/blog/",
            blog_hub_body,
            breadcrumbs=[("Updates", "/blog/")],
        ),
    )
    urls.append(("/blog/", "0.85", "weekly"))

    for slug, ttl, desc, dt, cat, content_html, art_img in all_posts:
        art_schema = {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": ttl,
            "description": desc,
            "datePublished": TODAY,
            "dateModified": TODAY,
            "author": {"@type": "Organization", "name": "Faisal Town Phase 2 Portal"},
        }
        art_body = f"""
        <section class="page-hero">
          <div class="container">
            <div class="breadcrumbs"><a href="../../index.html">Home</a> / <a href="../index.html">Updates</a> / Article</div>
            <h1>{ttl}</h1>
            <p>Published: {dt} • Reading time: 3 min</p>
          </div>
        </section>
        <section class="section">
          <div class="container" style="max-width:820px;">
            <figure style="margin:0 0 1.75rem 0;"><img src="../../{art_img}" alt="{ttl}" style="border-radius:12px;width:100%;aspect-ratio:16/9;object-fit:cover;"></figure>
            {content_html}
            {expand_blog_article(slug, ttl, dt)}
            {shared_investor_guide_block('../../')}
            <div class="callout">
              <strong>Need Latest Rates?</strong> Check the <a href="../../payment-plan/index.html">2026–2027 Payment Plan &amp; Calculator</a> or <a href="../../contact/index.html">Book a Site Visit</a>.
            </div>
          </div>
        </section>
        """
        write_page(
            f"blog/{slug}/index.html",
            layout(
                2,
                ttl if len(ttl) <= 60 else ttl[:57].rsplit(" ", 1)[0] + "...",
                desc,
                f"/blog/{slug}/",
                art_body,
                breadcrumbs=[("Updates", "/blog/"), (ttl, f"/blog/{slug}/")],
                extra_schemas=[art_schema],
                og_image=art_img,
            ),
        )
        urls.append((f"/blog/{slug}/", "0.75", "monthly"))

    # 5. SITEMAP.XML
    sitemap_entries = "\n".join(
        f"""  <url>
    <loc>{DOMAIN}{slug}</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{prio}</priority>
  </url>"""
        for slug, prio, freq in urls
    )
    sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{sitemap_entries}
</urlset>
"""
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap_xml)

    # 6. ROBOTS.TXT
    robots_txt = f"""User-agent: *
Allow: /
Disallow: /scripts/

Sitemap: {DOMAIN}/sitemap.xml
"""
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots_txt)

    # 7. .HTACCESS (LiteSpeed / Apache cPanel performance + caching + clean HTTPS)
    htaccess = """# Performance & SEO Optimization for cPanel / LiteSpeed
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/plain text/xml text/css application/javascript application/json image/svg+xml
</IfModule>

<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType image/webp "access plus 1 year"
  ExpiresByType image/jpeg "access plus 1 year"
  ExpiresByType image/png "access plus 1 year"
  ExpiresByType text/css "access plus 1 month"
  ExpiresByType application/javascript "access plus 1 month"
  ExpiresByType application/pdf "access plus 1 month"
</IfModule>

<IfModule mod_headers.c>
  Header set X-Content-Type-Options "nosniff"
  Header set X-Frame-Options "SAMEORIGIN"
  Header set Referrer-Policy "strict-origin-when-cross-origin"
</IfModule>
"""
    with open(os.path.join(ROOT, ".htaccess"), "w", encoding="utf-8") as f:
        f.write(htaccess)

    print(f"Built {len(urls)} pages + sitemap.xml + robots.txt + .htaccess")


if __name__ == "__main__":
    build_all()
