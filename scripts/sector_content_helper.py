
def build_rich_sector_body(slug, name, intro, rates, plan_img, custom):
    loc_note = custom["location_note"]
    focus_note = custom["focus_note"]
    amenities_note = custom["amenities_note"]
    invest_note = custom["invest_note"]
    siblings = custom["siblings"]

    plan_img_html = (
        f'<div class="card" style="margin-top:2rem;padding:0.75rem;"><h3>Official {name} Payment Plan Sheet</h3><img src="../../{plan_img}" alt="Faisal Town Phase 2 {name} Official Payment Plan" loading="lazy"></div>'
        if plan_img
        else ""
    )

    from build_site import render_table, render_faqs

    sib_links = "".join(
        f'<li><a href="../{s_slug}/index.html"><strong>{s_name}</strong> — Rates, Location &amp; Master Plan</a></li>'
        for s_slug, s_name in siblings
    )

    s_faqs = [
        (f"Where is {name} located in Faisal Town Phase 2?", f"{name} is strategically positioned within Faisal Town Phase 2 near Thalian Interchange on the M-2 Motorway. {loc_note}"),
        (f"What plot sizes are available in {name}?", f"{name} offers multiple plot categories (including 5.56 Marla, 8 Marla, 10.89 Marla, 14.22 Marla, 1 Kanal, and 2 Kanal residential plots or B+G+6 commercial plots) with flexible 42-to-48 month installments."),
        (f"Are development charges included in {name}?", "Yes, development charges are included in the quoted plot prices. Prime location charges (Corner +10%, Main Road +10%, Park Facing +5%, Corner + Main Road +15%) apply where applicable."),
        (f"Is there a discount on lump-sum payment in {name}?", "Yes, buyers who pay the full plot price in lump sum at booking receive a flat 15% special discount."),
        (f"What is the NOC status of {name}?", "Faisal Town Phase 2 falls under the Rawalpindi Development Authority (RDA) jurisdiction. Zedem International has a proven record of securing approvals for Faisal Town F-18, Faisal Hills, and Faisal Margalla City."),
        (f"How can I verify or book a plot in {name}?", "You can verify any file or book a plot at Faisal Tower, Faisal Town Phase 1, Fateh Jhang Road, Rawalpindi, or contact our marketing desk at +92 317 1548205."),
    ]

    body = f"""
    <section class="page-hero">
      <div class="container">
        <div class="breadcrumbs"><a href="../../index.html">Home</a> / <a href="../../master-plan/index.html">Sectors</a> / {name}</div>
        <h1>Faisal Town Phase 2 {name} — Location, Map &amp; Payment Plan 2026–2027</h1>
        <p>{intro}</p>
      </div>
    </section>

    <section class="section">
      <div class="container" style="max-width:960px;">

        <div class="card" style="background:var(--bg-subtle);margin-bottom:2rem;">
          <h2 style="font-size:1.15rem;margin-bottom:0.75rem;">Table of Contents</h2>
          <ol style="margin:0;padding-left:1.25rem;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:0.4rem 1.5rem;font-size:0.92rem;">
            <li><a href="#overview">{name} Overview</a></li>
            <li><a href="#developer">About the Developers</a></li>
            <li><a href="#noc">NOC &amp; Legal Status</a></li>
            <li><a href="#location">Location &amp; Nearby Landmarks</a></li>
            <li><a href="#master-plan">Master Plan &amp; Road Network</a></li>
            <li><a href="#plot-sizes">Plot Sizes &amp; Dimensions</a></li>
            <li><a href="#payment-plan">2026–2027 Payment Plan</a></li>
            <li><a href="#amenities">Features &amp; Amenities</a></li>
            <li><a href="#why-invest">Why Invest &amp; How to Book</a></li>
            <li><a href="#faqs">Frequently Asked Questions</a></li>
          </ol>
        </div>

        <article>
          <h2 id="overview">1. Faisal Town Phase 2 {name} Overview</h2>
          <p><strong>Faisal Town Phase 2 {name}</strong> is one of the most actively searched zones in the twin cities real estate market. {intro} {focus_note} Whether you are a family planning to build a modern home away from city congestion or a long-term investor targeting capital appreciation along the M-2 Motorway corridor, {name} combines strategic accessibility with transparent installment pricing.</p>
          <p>Unlike unorganized housing schemes that leave buyers uncertain about utilities and road widths, Faisal Town Phase 2 is master-planned across 80,000+ Kanals (with an expansion vision of 200,000 Kanals). Every sector—including {name}—is engineered with wide carpeted boulevards, underground electricity, dedicated parks, mosques, and commercial markaz zones. For a complete overview of all blocks, visit our <a href="../../master-plan/index.html">Faisal Town Phase 2 Master Plan</a> guide or compare rates on the <a href="../../payment-plan/index.html">2026–2027 Payment Plan &amp; Calculator</a>.</p>

          <h2 id="developer">2. About the Developers — Zedem International (Pvt.) Ltd.</h2>
          <p>Confidence in any real estate project begins with the credibility of its developer. Faisal Town Phase 2 is owned and developed by <strong>Zedem International (Pvt.) Ltd.</strong>, led by <strong>Chaudhry Abdul Majeed</strong>. With decades of proven delivery in Islamabad and Rawalpindi, the group has established a strong reputation for timely balloting, transparent file management, and rapid on-ground infrastructure execution.</p>
          <p>Before committing to {name}, buyers can physically inspect the developer's previously delivered projects, including <a href="../faisal-town-phase-1/index.html">Faisal Town Phase 1 (F-18)</a>, Faisal Hills (Taxila), Faisal Margalla City, and Faisal Residencia. Speaking with existing residents and reviewing road quality in those communities provides concrete proof of Zedem International's standards. Read more on our <a href="../../about/index.html">About Zedem International</a> page.</p>

          <h2 id="noc">3. Faisal Town Phase 2 {name} NOC &amp; Legal Status</h2>
          <p>Legal clarity is a top priority for both local homebuyers and overseas Pakistani investors. Faisal Town Phase 2 falls under the regulatory jurisdiction of the <strong>Rawalpindi Development Authority (RDA)</strong>. Zedem International has consistently followed formal approval procedures across all its earlier housing societies, which gives investors strong confidence in the project's regulatory trajectory.</p>
          <p>Before purchasing a new booking or resale file in {name}, always verify the registration number, payment ledger, and original allotment documents at the head office or through the official member portal. We have compiled a step-by-step <a href="../../noc/index.html">NOC &amp; Legal Verification Guide</a> and a <a href="../../blog/how-to-verify-faisal-town-phase-2-plot-file/index.html">Plot File Verification Checklist</a> to keep your investment 100% secure.</p>

          <h2 id="location">4. {name} Location, Access Routes &amp; Nearby Landmarks</h2>
          <p>Location is the primary driver of long-term property appreciation in Islamabad and Rawalpindi. {loc_note} With direct connectivity to the <strong>Lahore–Islamabad M-2 Motorway</strong> via Thalian Interchange, Chakri Road, and the <strong>Rawalpindi Ring Road</strong>, residents of {name} enjoy smooth, signal-free commutes to major business districts and the New Islamabad International Airport.</p>
          <div class="table-wrap" style="margin:1.25rem 0;">
            <table>
              <thead><tr><th>Key Landmark / Interchange</th><th>Approximate Drive Time</th></tr></thead>
              <tbody>
                <tr><td>Thalian Interchange (M-2 Motorway)</td><td>2 – 5 Minutes</td></tr>
                <tr><td>Rawalpindi Ring Road Interchange</td><td>Direct / 3 – 6 Minutes</td></tr>
                <tr><td>New Islamabad International Airport</td><td>8 – 12 Minutes</td></tr>
                <tr><td>Capital Smart City &amp; Top City-1</td><td>5 – 12 Minutes</td></tr>
                <tr><td>Srinagar Highway &amp; Zero Point Islamabad</td><td>22 – 28 Minutes</td></tr>
              </tbody>
            </table>
          </div>
          <p>Explore our detailed <a href="../../location/index.html">Faisal Town Phase 2 Location Map</a> and read our analysis on <a href="../../blog/rawalpindi-ring-road-impact-on-faisal-town-2/index.html">how Rawalpindi Ring Road boosts property values</a> and <a href="../srinagar-highway-access/index.html">Srinagar Highway connectivity</a>.</p>

          <h2 id="master-plan">5. Master Plan &amp; Sector Layout</h2>
          <p>The layout of {name} follows modern urban planning principles designed to prevent traffic bottlenecks and maximize green open spaces. The society features a <strong>350ft to 365ft wide Main Boulevard</strong>, 120ft–180ft sector avenues, and minimum 40ft carpeted internal streets. All utility lines—including electricity, water supply, gas, and fiber-optic internet—are planned underground to preserve clean streetscapes.</p>
          <p>Each sector incorporates dedicated green belts, family parks, sector mosques, and local commercial markaz areas within walking distance. You can download the complete <a href="../../assets/pdfs/faisal-town-2-official-master-plan.pdf" download>Official Master Plan PDF (11 MB)</a> directly from our portal.</p>

          <h2 id="plot-sizes">6. Plot Sizes &amp; Dimensions Available in {name}</h2>
          <p>{name} accommodates diverse family requirements and investment budgets with standardized plot dimensions:</p>
          <ul>
            <li><strong>5.56 Marla (25 × 50 ft):</strong> The most popular entry-level category for nuclear families and first-time investors seeking high liquidity and easy resale.</li>
            <li><strong>8 Marla (30 × 60 ft):</strong> Ideal for mid-sized modern homes with generous front lawns and car parking space.</li>
            <li><strong>10.89 Marla (35 × 70 ft):</strong> A balanced luxury size offering spacious bedrooms, double-unit potential, and strong rental demand.</li>
            <li><strong>14.22 Marla (40 × 80 ft):</strong> Designed for larger families wanting expansive living rooms, servant quarters, and outdoor entertaining areas.</li>
            <li><strong>1 Kanal (50 × 90 ft) &amp; 2 Kanal (75 × 120 ft):</strong> Premium estate plots tailored for custom-built villas and long-term wealth preservation.</li>
          </ul>

          <h2 id="payment-plan">7. {name} Payment Plan 2026–2027</h2>
          <p>Under the revised November 2026 pricing structure, all residential plot rates in {name} <strong>include development charges</strong>, eliminating hidden post-balloting surprises. Buyers can book with an affordable down payment and spread the balance over <strong>42 to 48 monthly installments</strong>, or avail a flat <strong>15% special discount on lump-sum payment</strong>.</p>
          {render_table(rates, col1="Category / Size")}
          {plan_img_html}
          <div class="callout">
            <strong>Prime Location Charges:</strong> Corner (+10%), Main Road (+10%), Park Facing (+5%), and Corner + Main Road (+15%) apply as per society policy. Use our <a href="../../payment-plan/index.html#payment-calculator">Interactive Payment Calculator</a> to compute exact totals and lump-sum savings, or <a href="../../assets/pdfs/faisal-town-phase-2-payment-plan-2026-2027.pdf" download>Download the 2026–2027 Payment Plan PDF</a>.
          </div>

          <h2 id="amenities">8. Features &amp; Lifestyle Amenities</h2>
          <p>{amenities_note} Key community facilities accessible to residents of {name} include:</p>
          <ul>
            <li><strong>24/7 Gated Security:</strong> Perimeter boundary wall, RFID access gates, CCTV surveillance, and trained security patrols.</li>
            <li><strong>Education &amp; Healthcare:</strong> Direct access to <a href="../education-city/index.html">Education City</a> campuses, schools, and modern medical clinics.</li>
            <li><strong>Sports &amp; Recreation:</strong> Access to <a href="../sports-city/index.html">Sports City</a> featuring a cricket stadium, football ground, tennis courts, and fitness clubs.</li>
            <li><strong>Commercial &amp; Retail Hubs:</strong> Nearby <a href="../commercial-plots/index.html">Commercial Plots (B+G+6)</a>, shopping malls, banks, and international food chains.</li>
          </ul>

          <h2 id="why-invest">9. Why Invest in {name} &amp; How to Book</h2>
          <p>{invest_note} Compared to mature neighboring societies like <a href="../../blog/faisal-town-phase-2-vs-top-city-1/index.html">Top City-1</a> or higher-priced options like <a href="../../blog/faisal-town-phase-2-vs-capital-smart-city/index.html">Capital Smart City</a>, Faisal Town Phase 2 offers a lower entry threshold with substantial upside as Rawalpindi Ring Road and on-ground development progress.</p>
          <h3>Required Documents for Booking</h3>
          <ol>
            <li>2 copies of Applicant's CNIC / NICOP (for overseas Pakistanis—see our <a href="../../blog/overseas-pakistani-booking-guide/index.html">Overseas Booking Guide</a>)</li>
            <li>2 copies of Next-of-Kin / Nominee CNIC</li>
            <li>2 passport-size photographs</li>
            <li>Pay Order / Cross-Cheque in favor of the official company account</li>
          </ol>
          <p>For biometric file transfer details, read our <a href="../transfer-process/index.html">Plot Transfer &amp; Verification Guide</a> or <a href="../../contact/index.html">Book a Guided Site Visit</a> with our Rawalpindi desk at Faisal Tower, Faisal Town Phase 1.</p>

          <h2 id="related-sectors">10. Explore Related Sectors &amp; Updates</h2>
          <div class="grid-2" style="margin:1.25rem 0;">
            <div class="card">
              <h3>Nearby &amp; Related Sectors</h3>
              <ul>
                {sib_links}
              </ul>
            </div>
            <div class="card">
              <h3>Latest Guides &amp; News</h3>
              <ul>
                <li><a href="../../blog/development-update-december-2026/index.html">December 2026 Development Update</a></li>
                <li><a href="../../blog/faisal-town-phase-2-vs-capital-smart-city/index.html">Faisal Town Phase 2 vs Capital Smart City</a></li>
                <li><a href="../../blog/how-to-verify-faisal-town-phase-2-plot-file/index.html">How to Verify Your Plot File</a></li>
                <li><a href="../balloting-possession/index.html">Balloting &amp; Possession Schedule</a></li>
              </ul>
            </div>
          </div>

          <h2 id="faqs">11. Frequently Asked Questions — {name}</h2>
          {render_faqs(s_faqs)}
        </article>
      </div>
    </section>
    """
    return body, s_faqs
