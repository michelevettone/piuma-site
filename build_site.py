#!/usr/bin/env python3
"""Generate the localized static Piuma site. Run from this folder: python3 build_site.py"""
import json
import pathlib
from content import LANGS, CONTENT

import hashlib
ROOT = pathlib.Path(__file__).resolve().parent


def asset(path):
    data = (ROOT / path.lstrip("/")).read_bytes()
    return f"{path}?v={hashlib.md5(data).hexdigest()[:8]}"
THEME_TAG = {"en": "Theme", "it": "Tema", "es": "Tema", "fr": "Thème", "pt-BR": "Tema", "pt-PT": "Tema", "de": "Thema"}
APPLE_ICON = '<svg class="cta-apple" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.702"/></svg>'
SITE = "https://piuma.michelevettone.com/"
OG_LOCALE = {"en": "en_US", "it": "it_IT", "es": "es_ES", "fr": "fr_FR", "pt-BR": "pt_BR", "pt-PT": "pt_PT", "de": "de_DE"}


def seo_links(code, path_fn):
    canonical = SITE + path_fn("")
    lines = [
        f'<link rel="canonical" href="{canonical}">',
        '<meta name="robots" content="index,follow">',
    ]
    for lc, prefix, _ in LANGS:
        lines.append(f'<link rel="alternate" hreflang="{lc}" href="{SITE}{path_fn(prefix)}">')
    lines.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}{path_fn("")}">')
    lines.append(f'<meta property="og:url" content="{canonical}">')
    lines.append(f'<meta property="og:locale" content="{OG_LOCALE[code]}">')
    return "\n".join(lines)


def lang_links(current, path_fn):
    rows = []
    for code, prefix, name in LANGS:
        href = path_fn(prefix)
        current_attr = ' aria-current="true"' if code == current else ""
        rows.append(
            f'<li><a href="{href}" hreflang="{code}" lang="{code}" data-code="{code}"{current_attr}>{name}</a></li>'
        )
    return "\n".join(rows)


def switch(current, c, path_fn):
    return (
        f'<details class="lang-switch">'
        f'<summary aria-label="{c["lang_label"]}">{current}<span class="lang-caret" aria-hidden="true"></span></summary>'
        f'<ul class="lang-menu">{lang_links(current, path_fn)}</ul></details>'
    )


def landing_html(code, prefix, c):
    home = "/" + prefix
    privacy = "/" + prefix + "privacy/"
    support = "/" + prefix + "support/"
    download = "/" + prefix + "download-ios"
    themes_json = json.dumps(c["themes"], ensure_ascii=False)
    first = c["themes"][0]
    ticker_items = []
    for t in c["themes"]:
        ticker_items.append(f'<span>{t["theme"]} · {t["word"]}</span><i>✦</i>')
    ticker = "\n        ".join(ticker_items + ticker_items)
    tags = "".join(f"<li>{t}</li>" for t in c["tags"])
    jsonld = json.dumps({
        "@context": "https://schema.org",
        "@type": "MobileApplication",
        "name": "Piuma",
        "description": c["meta_desc"],
        "operatingSystem": "iOS 18+",
        "applicationCategory": "GameApplication",
        "url": SITE + prefix,
        "downloadUrl": "https://apps.apple.com/app/id6845551393",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "inLanguage": [lc for lc, _, _ in LANGS],
    }, ensure_ascii=False)
    return f'''<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c["meta_title"]}</title>
<meta name="description" content="{c["meta_desc"]}">
<meta property="og:title" content="{c["meta_title"]}">
<meta property="og:description" content="{c["og_desc"]}">
<meta property="og:type" content="website">
{seo_links(code, lambda p: p)}
<meta name="twitter:card" content="summary">
<script type="application/ld+json">{jsonld}</script>
<meta name="theme-color" content="#FEF9EF">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="{asset("/landing.css")}">
</head>
<body>

<a class="skip-link" href="#landing-main">{c["skip"]}</a>

<main id="landing">
  <header class="site-head" id="siteHeader">
    <div class="head-inner">
      <a class="brand-link" href="{home}" aria-label="Piuma">PIUMA</a>
      <nav class="nav" aria-label="{c["nav_modes"]}">
        <a href="#how">{c["nav_how"]}</a>
        <a href="#modes">{c["nav_modes"]}</a>
        <a href="#details">{c["nav_details"]}</a>
        {switch(code, c, lambda p: "/" + p)}
        <a class="nav-cta" href="{download}">{c["nav_download"]}</a>
      </nav>
    </div>
    <div class="scroll-track" aria-hidden="true"><div id="scrollProgress"></div></div>
  </header>

  <div id="landing-main" class="landing" tabindex="-1">
    <section class="hero" aria-labelledby="hero-title">
      <div class="hero-copy" data-reveal>
        <p class="eyebrow">{c["eyebrow"]}</p>
        <h1 class="hero-title" id="hero-title">PIUMA</h1>
        <p class="tagline">{c["tagline_a"]}<em>{c["tagline_em"]}</em></p>
        <p class="lede">{c["lede"]}</p>
        <div class="hero-actions">
          <a class="cta" href="{download}">{APPLE_ICON} {c["cta"]} <span aria-hidden="true">→</span></a>
          <a class="text-link" href="#how">{c["see_how"]} <span aria-hidden="true">↓</span></a>
        </div>
        <ul class="hero-tags" aria-label="{c["details_eyebrow"]}">{tags}</ul>
      </div>

      <div class="hero-art" data-reveal style="--d:.12s">
        <span class="float-tile ft1" aria-hidden="true">P</span>
        <span class="float-tile ft2" aria-hidden="true">A</span>
        <span class="float-tile ft3" aria-hidden="true">U</span>
        <div class="poster">
          <div class="theme-carousel" id="themeCarousel" aria-label="Piuma">
            <div class="tc-card" id="tcCard">
              <div class="tc-clip">
                <span class="tc-tag">{THEME_TAG[code]}</span>
                <div class="tc-title" id="tcTitle">{first["theme"]}</div>
                <div class="tc-mascot" aria-hidden="true">
                  <img class="tc-body" src="/mascot-body.png" alt="">
                  <img class="tc-face tc-neutral" src="/mascot-face-neutral.png" alt="">
                  <img class="tc-face tc-shout" src="/mascot-face-shout.png" alt="">
                  <div class="tc-lines"><span></span><span></span><span></span></div>
                </div>
              </div>
              <span class="tc-word" id="tcWord">{first["word"]}</span>
            </div>
          </div>
          <noscript><style>.tc-word {{ opacity: 1 !important; transform: rotate(-7deg) !important; }}</style></noscript>
        </div>
      </div>
    </section>

    <div class="ticker" aria-hidden="true">
      <div class="ticker-track">
        {ticker}
      </div>
    </div>

    <section class="section" aria-labelledby="how-title">
      <div class="section-head" id="how" data-reveal>
        <p class="eyebrow">{c["how_eyebrow"]}</p>
        <h2 id="how-title">{c["how_title_a"]}<br><em>{c["how_title_em"]}</em></h2>
        <p class="section-lede">{c["how_lede"]}</p>
      </div>

      <div class="steps">
        <article class="step-card" data-reveal>
          <span class="step-num">01</span>
          <div class="step-visual step-hand" aria-hidden="true">
            <span class="mini-tile" style="--r:-5deg;--y:4px">A</span>
            <span class="mini-tile" style="--r:3deg;--y:-3px">P</span>
            <span class="mini-tile" style="--r:-2deg;--y:5px">R</span>
            <span class="mini-tile" style="--r:5deg;--y:-2px">O</span>
            <span class="mini-tile" style="--r:-4deg;--y:3px">E</span>
          </div>
          <h3>{c["step1_title"]}</h3>
          <p>{c["step1_body"]}</p>
        </article>

        <article class="step-card" data-reveal style="--d:.08s">
          <span class="step-num">02</span>
          <div class="step-visual step-say" aria-hidden="true">
            <span class="say-letter">B</span>
            <span class="say-word">{c["say_word"]}</span>
          </div>
          <h3>{c["step2_title"]}</h3>
          <p>{c["step2_body"]}</p>
        </article>

        <article class="step-card" data-reveal style="--d:.16s">
          <span class="step-num">03</span>
          <div class="step-visual step-theme" aria-hidden="true">
            <span class="theme-dots"><i></i><i></i><i></i></span>
            <span class="theme-shift">{c["next_theme"]}</span>
          </div>
          <h3>{c["step3_title"]}</h3>
          <p>{c["step3_body"]}</p>
        </article>
      </div>
    </section>

    <section class="section" aria-labelledby="modes-title">
      <div class="section-head" id="modes" data-reveal>
        <p class="eyebrow">{c["modes_eyebrow"]}</p>
        <h2 id="modes-title">{c["modes_title_a"]}<br><em>{c["modes_title_em"]}</em></h2>
        <p class="section-lede">{c["modes_lede"]}</p>
      </div>

      <div class="mode-grid">
        <article class="mode-card mode-party" data-reveal>
          <span class="tag">{c["mode_party_tag"]}</span>
          <h3>{c["mode_party_title"]}</h3>
          <p>{c["mode_party_body"]}</p>
          <div class="mode-art party-art" aria-hidden="true">
            <span class="p-chip c1">LUCA</span><span class="p-chip c2">SARA</span><span class="p-chip c3">MIA</span>
          </div>
        </article>

        <article class="mode-card mode-daily" data-reveal style="--d:.07s">
          <span class="tag">{c["mode_daily_tag"]}</span>
          <h3>{c["mode_daily_title"]}</h3>
          <p>{c["mode_daily_body"]}</p>
          <div class="mode-art daily-art" aria-hidden="true">
            <span class="day-chip on">11</span><span class="day-chip on">12</span><span class="day-chip on">13</span>
            <span class="day-chip gap">14</span><span class="day-chip on">15</span><span class="day-chip today">18</span>
          </div>
        </article>

        <article class="mode-card mode-write" data-reveal style="--d:.14s">
          <span class="tag">{c["mode_write_tag"]}</span>
          <h3>{c["mode_write_title"]}</h3>
          <p>{c["mode_write_body"]}</p>
          <div class="mode-art write-art" aria-hidden="true">
            <span class="write-letter">B</span><span class="write-word">{c["say_word"]}</span>
          </div>
        </article>

        <article class="mode-card mode-solo" data-reveal style="--d:.21s">
          <span class="tag">{c["mode_solo_tag"]}</span>
          <h3>{c["mode_solo_title"]}</h3>
          <p>{c["mode_solo_body"]}</p>
          <div class="mode-art solo-art" aria-hidden="true">
            <span class="solo-tile">S</span><span class="solo-tile">O</span><span class="solo-tile">L</span><span class="solo-tile">O</span>
          </div>
        </article>
      </div>
    </section>

    <section class="section" aria-labelledby="details-title">
      <div class="section-head" id="details" data-reveal>
        <p class="eyebrow">{c["details_eyebrow"]}</p>
        <h2 id="details-title">{c["details_title_a"]}<br><em>{c["details_title_em"]}</em></h2>
      </div>

      <div class="stats" aria-label="{c["details_eyebrow"]}">
        <article class="stat-card" data-reveal>
          <span class="stat-num">2–8</span>
          <span class="micro">{c["stat_players_label"]}</span>
          <p>{c["stat_players_desc"]}</p>
        </article>
        <article class="stat-card" data-reveal style="--d:.06s">
          <span class="stat-num" data-count="193">193</span>
          <span class="micro">{c["stat_themes_label"]}</span>
          <p>{c["stat_themes_desc"]}</p>
        </article>
        <article class="stat-card" data-reveal style="--d:.12s">
          <span class="stat-num" data-count="7">7</span>
          <span class="micro">{c["stat_languages_label"]}</span>
          <p>{c["stat_languages_desc"]}</p>
        </article>
        <article class="stat-card" data-reveal style="--d:.18s">
          <span class="stat-num" data-count="0">0</span>
          <span class="micro">{c["stat_accounts_label"]}</span>
          <p>{c["stat_accounts_desc"]}</p>
        </article>
      </div>

      <div class="detail-grid">
        <article class="detail-card" data-reveal>
          <h3>{c["detail1_title"]}</h3>
          <p>{c["detail1_body"]}</p>
        </article>
        <article class="detail-card" data-reveal style="--d:.06s">
          <h3>{c["detail2_title"]}</h3>
          <p>{c["detail2_body"]}</p>
        </article>
        <article class="detail-card" data-reveal style="--d:.12s">
          <h3>{c["detail3_title"]}</h3>
          <p>{c["detail3_body"]}</p>
        </article>
        <article class="detail-card" data-reveal style="--d:.18s">
          <h3>{c["detail4_title"]}</h3>
          <p>{c["detail4_body"]}</p>
        </article>
      </div>
    </section>

    <section id="download" class="section download" aria-labelledby="download-title">
      <div class="download-ticket" data-reveal>
        <div class="download-copy">
          <p class="eyebrow">{c["download_eyebrow"]}</p>
          <h2 id="download-title">{c["download_title_a"]}<br><em>{c["download_title_em"]}</em></h2>
          <p class="section-lede">{c["download_lede"]}</p>
          <div class="hero-actions">
            <a class="cta" href="{download}">{APPLE_ICON} {c["cta"]} <span aria-hidden="true">→</span></a>
          </div>
        </div>
        <div class="download-art" aria-hidden="true">
          <img class="dl-mascot" src="/mascot-body.png" alt="">
          <img class="dl-face" src="/mascot-face-neutral.png" alt="">
          <span class="dl-tile dt1">P</span>
          <span class="dl-tile dt2">A</span>
        </div>
      </div>
    </section>

    <footer class="foot">
      <span class="foot-links">
        <a class="mono" href="{privacy}">{c["footer_privacy"]}</a>
        <a class="mono" href="{support}">{c["footer_support"]}</a>
        <a class="mono" href="https://michelevettone.com">michelevettone.com</a>
        <a class="social-badge" href="https://www.instagram.com/playpiuma" target="_blank" rel="me noopener" aria-label="Instagram">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1.1" fill="currentColor" stroke="none"/></svg>
        </a>
        <a class="social-badge" href="https://www.facebook.com/people/Piuma-Speak-Out-Loud/61597954160081/" target="_blank" rel="me noopener" aria-label="Facebook">
          <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M15 4h-2.5A4.5 4.5 0 0 0 8 8.5V11H6v4h2v5h4v-5h3l.8-4H12V8.8c0-.6.4-1 1-1h2V4z"/></svg>
        </a>
      </span>
      <span class="foot-note">{c["footer_note"]}</span>
    </footer>
  </div>
</main>

<main id="redirect" hidden>
  <div class="ticket">
    <div class="brand">Piuma</div>
    <div id="label" class="rlabel">Opening the room…</div>
    <p id="message" class="rmsg">One moment, taking you to the room.</p>
    <a id="open" class="button" hidden>Open the room</a>
    <p id="hint" class="rhint" hidden>Open this link in a browser on the same Wi‑Fi as the host, or on one phone’s hotspot.</p>
  </div>
</main>

<script id="themeData" type="application/json">{themes_json}</script>
<script src="{asset("/landing.js")}"></script>
<script src="{asset("/lang.js")}"></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "5adba7934c7e4601b03d5f27a4471a8a"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
'''


def legal_head(code, title, description, path_fn, css="/style.css"):
    return f'''<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>{title}: Piuma</title>
<meta name="description" content="{description}">
{seo_links(code, path_fn)}
<meta name="theme-color" content="#FEF9EF">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="{asset(css)}">
</head>'''


def legal_header(code, c, home, label, path_fn):
    return f'''<body>
<div class="top-wrap">
  <header class="top">
    <a class="mono" href="{home}">← Piuma</a>
    <div class="head-right">
      <span class="micro">{label}</span>
      {switch(code, c, path_fn)}
    </div>
  </header>
</div>'''


def privacy_html(code, prefix, c):
    home = "/" + prefix
    path_fn = lambda p: "/" + p + "privacy/"
    sections = []
    for sec in c["privacy_sections"]:
        paragraphs = "\n  ".join(f"<p>{p}</p>" for p in sec["p"])
        sections.append(f'  <h2>{sec["h"]}</h2>\n  {paragraphs}')
    body = "\n\n".join(sections)
    return f'''{legal_head(code, c["privacy_title"], c["privacy_lede"], path_fn)}
{legal_header(code, c, home, c["privacy_title"], path_fn)}
<main>
  <h1 class="title">{c["privacy_title"]}</h1>
  <p class="lede">{c["privacy_lede"]}</p>
  <p class="meta">{c["privacy_updated"]}</p>

{body}
</main>
<footer>
  <span>{c["footer_legal"]}</span>
</footer>
<script src="{asset("/lang.js")}"></script>
</body>
</html>
'''


def support_html(code, prefix, c):
    home = "/" + prefix
    path_fn = lambda p: "/" + p + "support/"
    req = "\n    ".join(f"<li>{x}</li>" for x in c["support_req"])
    how = "\n    ".join(f"<li>{x}</li>" for x in c["support_how"])
    faqs = "\n  ".join(f'<h3>{f["q"]}</h3>\n  <p>{f["a"]}</p>' for f in c["support_faq"])
    return f'''{legal_head(code, c["support_title"], c["support_title"] + " for Piuma", path_fn)}
{legal_header(code, c, home, c["support_title"], path_fn)}
<main>
  <h1 class="title">{c["support_title"]}</h1>
  <p class="meta">{c["support_updated"]}</p>

  <h2>{c["support_req_h"]}</h2>
  <ul>
    {req}
  </ul>

  <h2>{c["support_how_h"]}</h2>
  <ol>
    {how}
  </ol>

  <h2>{c["support_q_h"]}</h2>
  {faqs}

  <h2>{c["support_contact_h"]}</h2>
  <!--email_off-->
  <p>{c["support_contact"]}</p>
  <!--/email_off-->
</main>
<footer>
  <span>{c["footer_legal"]}</span>
</footer>
<script src="{asset("/lang.js")}"></script>
</body>
</html>
'''


DOWNLOAD_CSS = '''  @font-face { font-family: 'Syne'; src: url('/Syne-ExtraBold.ttf') format('truetype'); font-weight: 800; font-display: swap; }
  @font-face { font-family: 'Space Grotesk'; src: url('/SpaceGrotesk-Regular.ttf') format('truetype'); font-weight: 400; font-display: swap; }
  @font-face { font-family: 'Space Grotesk'; src: url('/SpaceGrotesk-Bold.ttf') format('truetype'); font-weight: 700; font-display: swap; }
  @font-face { font-family: 'JetBrains Mono'; src: url('/JetBrainsMono-Bold.ttf') format('truetype'); font-weight: 700; font-display: swap; }
  :root { color-scheme: light; --bone:#FEF9EF; --paper:#F5F0E6; --ink:#141413; --muted:#5C5A55; --accent:#E63946; --ochre:#E9C46A; }
  * { box-sizing: border-box; }
  html, body { margin: 0; min-height: 100%; }
  body { background-color: var(--bone); background-image: radial-gradient(rgba(20,20,19,0.05) 0.7px, transparent 0.7px), radial-gradient(rgba(230,57,70,0.035) 0.7px, transparent 0.7px); background-size: 6px 6px, 11px 11px; background-position: 0 0, 3px 4px; color: var(--ink); font-family: 'Space Grotesk', -apple-system, BlinkMacSystemFont, sans-serif; -webkit-font-smoothing: antialiased; }
  .mono { font-family: 'JetBrains Mono', ui-monospace, monospace; font-size: 11px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--ink); text-decoration: none; }
  .micro { font-family: 'JetBrains Mono', ui-monospace, monospace; font-size: 10px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--accent); }
  .top-wrap { border-bottom: 2px solid var(--ink); background: var(--bone); }
  .top { max-width: 960px; margin: 0 auto; padding: 0 24px; height: 64px; display: flex; align-items: center; justify-content: space-between; gap: 16px; }
  a.mono:hover { color: var(--accent); }
  .head-right { display: flex; align-items: center; gap: 12px; }
  .lang-switch { position: relative; display: inline-flex; align-items: center; }
  .lang-switch summary { list-style: none; cursor: pointer; display: inline-flex; align-items: center; gap: 5px; font-family: 'JetBrains Mono', monospace; font-size: 10px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); padding: 6px 0; line-height: 1; }
  .lang-switch summary::-webkit-details-marker { display: none; }
  .lang-switch summary:hover, .lang-switch[open] summary { color: var(--ink); }
  .lang-caret { width: 0; height: 0; border-left: 4px solid transparent; border-right: 4px solid transparent; border-top: 5px solid currentColor; display: inline-block; transition: transform .15s ease; }
  .lang-switch[open] .lang-caret { transform: rotate(180deg); }
  .lang-menu { position: absolute; top: calc(100% + 8px); right: 0; z-index: 60; min-width: 168px; max-height: calc(100svh - 96px); overflow-y: auto; overscroll-behavior: contain; margin: 0; padding: 6px 0; list-style: none; background: var(--paper); border: 2px solid var(--ink); box-shadow: 4px 4px 0 var(--ink); }
  .lang-menu a { display: block; padding: 8px 14px; white-space: nowrap; font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 13px; color: var(--ink); text-decoration: none; }
  .lang-menu a:hover, .lang-menu a:focus-visible, .lang-menu a[aria-current='true'] { background: var(--ochre); color: var(--ink); }
  .sr-only { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0,0,0,0); white-space: nowrap; border: 0; }
  main { max-width: 960px; margin: 0 auto; padding: 56px 24px 48px; display: flex; justify-content: center; }
  .ticket { width: 100%; max-width: 520px; padding: 36px 32px 32px; background: var(--paper); border: 2px solid var(--ink); box-shadow: 8px 8px 0 var(--ink); }
  .kicker { margin: 0 0 18px; font-family: 'JetBrains Mono', ui-monospace, monospace; font-size: 11px; font-weight: 700; letter-spacing: 0.09em; text-transform: uppercase; color: var(--accent); }
  h1 { font-family: 'Syne', 'Arial Black', Arial, sans-serif; font-weight: 800; font-size: clamp(24px, 8vw, 52px); line-height: 1.02; letter-spacing: -0.04em; text-transform: uppercase; margin: 0 0 18px; overflow-wrap: break-word; }
  h1 em { font-style: normal; color: var(--accent); }
  .lede { font-size: 17px; line-height: 1.55; color: var(--muted); margin: 0 0 24px; }
  .button { display: inline-block; padding: 14px 18px; background: var(--accent); color: var(--bone); border: 2px solid var(--ink); box-shadow: 4px 4px 0 var(--ink); text-decoration: none; font-family: 'Space Grotesk', sans-serif; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; font-size: 13px; }
  .button:hover { transform: translate(-2px, -2px); box-shadow: 6px 6px 0 var(--ink); }
  .button:active { transform: translate(3px, 3px); box-shadow: none; }
  .hint { margin: 18px 0 0; font-size: 12px; line-height: 1.45; color: var(--muted); }
  @media (max-width: 760px) {
    .top { height: 56px; padding: 0 16px; }
    main { padding: 32px 16px 32px; }
    .ticket { padding: 26px 20px 24px; box-shadow: 5px 5px 0 var(--ink); }
    .top .micro { display: none; }
  }'''


def download_html(code, prefix, c):
    home = "/" + prefix
    path_fn = lambda p: "/" + p + "download-ios"
    return f'''<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<!-- One-second delay: it gives the Cloudflare analytics beacon time to send. -->
<meta http-equiv="refresh" content="1; url=https://apps.apple.com/app/id6845551393">
<title>{c["meta_title"]}</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{SITE}{prefix}download-ios">
<meta name="theme-color" content="#FEF9EF">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<style>
{DOWNLOAD_CSS}
</style>
</head>
<body>
<div class="top-wrap">
  <header class="top">
    <a class="mono" href="{home}">← Piuma</a>
    <div class="head-right">
      <span class="micro">{c["dl_badge"]}</span>
      {switch(code, c, path_fn)}
    </div>
  </header>
</div>
<main>
  <section class="ticket">
    <p class="kicker">{c["dl_badge"]}</p>
    <h1>{c["dl_opening_a"]}<em>{c["dl_opening_em"]}</em>…</h1>
    <p class="lede">{c["dl_lede"]}</p>
    <a class="button" href="https://apps.apple.com/app/id6845551393">{c["dl_button"]}</a>
    <p class="hint">{c["dl_hint"]}</p>
  </section>
</main>
<script src="{asset("/lang.js")}"></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "5adba7934c7e4601b03d5f27a4471a8a"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
'''


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


for code, prefix, _ in LANGS:
    c = CONTENT[code]
    base = ROOT / prefix
    write(base / "index.html", landing_html(code, prefix, c))
    write(base / "privacy" / "index.html", privacy_html(code, prefix, c))
    write(base / "support" / "index.html", support_html(code, prefix, c))
    write(base / "download-ios.html", download_html(code, prefix, c))

# robots.txt, sitemap.xml, 404
write(ROOT / "robots.txt", """User-agent: *
Allow: /
Disallow: /download-ios
Disallow: /*/download-ios
Sitemap: https://piuma.michelevettone.com/sitemap.xml
""")

urls = []
for code, prefix, _ in LANGS:
    for suffix in ["", "privacy/", "support/"]:
        loc = SITE + prefix + suffix
        alternates = "".join(
            f'    <xhtml:link rel="alternate" hreflang="{lc}" href="{SITE}{p}{suffix}"/>\n'
            for lc, p, _ in LANGS
        )
        alternates += f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{suffix}"/>\n'
        priority = "1.0" if suffix == "" else "0.5"
        urls.append(
            f'  <url>\n    <loc>{loc}</loc>\n    <lastmod>2026-12-18</lastmod>\n'
            f'    <changefreq>monthly</changefreq>\n    <priority>{priority}</priority>\n'
            f'{alternates}  </url>'
        )
write(ROOT / "sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
      'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
      + "\n".join(urls) + "\n</urlset>\n")

write(ROOT / "404.html", """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Page not found: Piuma</title>
<link rel="stylesheet" href="/style.css">
</head>
<body>
<div class="top-wrap"><header class="top"><a class="mono" href="/">← Piuma</a><div class="head-right"><span class="micro">404</span></div></header></div>
<main>
  <h1 class="title">404</h1>
  <p class="lede">Page not found.</p>
  <p><a href="/">Back to Piuma</a></p>
</main>
</body>
</html>
""")

print("site generated:", ", ".join(code for code, _, _ in LANGS))
