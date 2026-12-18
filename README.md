# Piuma site

Static site for https://piuma.michelevettone.com (landing, privacy, support, App Store redirect).

- Edit copy in `content.py` (7 locales: en, it, es, fr, pt-BR, pt-PT, de) and templates/styles in `build_site.py`, `landing.css`, `landing.js`.
- Generate localized pages: `python3 build_site.py` (English at `/`, others at `/it/`, `/es/`, `/fr/`, `/pt-BR/`, `/pt-PT/`, `/de/`; privacy and support duplicated under each prefix).
- Deploy with wrangler (Cloudflare Pages project `piuma`, direct upload):

```sh
export PATH="/opt/homebrew/opt/node@24/bin:$PATH"
npx --yes wrangler@4.175.0 pages deploy . --project-name piuma --branch main --commit-dirty=true
```

- Language: `/` auto-redirects to the browser-language locale on first visit and remembers an explicit selector choice in `localStorage` (`piuma.lang`); localized pages live under `/it/`, `/es/`, `/fr/`, `/pt-BR/`, `/pt-PT/`, `/de/`.
- SEO: canonical + hreflang alternates on every page, `robots.txt`, `sitemap.xml` (landing/privacy/support × 7 locales), JSON-LD `MobileApplication` on landing, custom `404.html`.
