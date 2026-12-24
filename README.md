# Faisal Town Phase 2 — High-Speed SEO Portal

A lightweight, static HTML/CSS/JS real estate portal engineered to outrank `faisaltown2.com.pk` on Google with faster load times, clean technical SEO, interactive tools, and zero spam.

## Quick Setup Before Going Live
1. **Update Domain & Contact Details:**
   - Edit `assets/js/site-config.js` with your real `domain`, `phoneDisplay`, `phoneRaw`, and `email`.
   - Update `DOMAIN = "https://yourdomain.com.pk"` in `scripts/build_site.py` and re-run `python3 scripts/build_site.py` so `canonical` tags, `og:url`, `robots.txt`, and `sitemap.xml` point to your live domain.
2. **Deploy to cPanel / File Manager:**
   - **Option A (Recommended — Git Pull):** In cPanel → **Git™ Version Control**, clone `https://github.com/mubashar154/faisal-town-phase-2.git` into `public_html` (or deploy via `.cpanel.yml`). Whenever new pages or updates are pushed, click **Update from Remote**.
   - **Option B (Manual Upload):** Download the repository as a `.zip`, upload to `public_html` in cPanel File Manager, and extract.
3. **Google Search Console:**
   - Verify your domain in Google Search Console and submit `https://yourdomain.com.pk/sitemap.xml`.
