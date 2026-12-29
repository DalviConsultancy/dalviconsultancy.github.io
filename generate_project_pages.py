#!/usr/bin/env python3
"""Render projects/*.html from projects_data.json using the shared
Engineered Editorial template (see DESIGN.md). Idempotent: run any time
the data or template changes, then rebuild CSS if new classes appeared."""

import html
import json
from pathlib import Path

ROOT = Path(__file__).parent
DATA = json.loads((ROOT / "projects_data.json").read_text())

SITE = "https://consult.dalvigroup.co.in"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def nav_html() -> str:
    return f"""
<a href="#main" class="skip-link">Skip to content</a>

<nav id="main-nav" class="site-nav" role="navigation" aria-label="Main navigation">
  <div class="max-w-site mx-auto px-6 md:px-10 h-[72px] flex items-center justify-between">
    <a href="../index.html" class="flex items-center gap-3" aria-label="Dalvi Consultancy — home">
      <img src="../logo.svg" alt="" class="w-8 h-8 rounded-sm" width="32" height="32">
      <span class="font-semibold text-[17px] tracking-tight text-ink">Dalvi&nbsp;Consultancy</span>
    </a>
    <div class="hidden md:flex items-center gap-8">
      <a href="../index.html#work" class="nav-link">Work</a>
      <a href="../index.html#services" class="nav-link">Services</a>
      <a href="../index.html#products" class="nav-link">Products</a>
      <a href="../index.html#contact" class="nav-link">Contact</a>
      <button onclick="toggleCommandPalette(true)" class="flex items-center gap-2 px-3 py-1.5 border border-rule text-ink-soft hover:text-ink hover:border-ink-soft rounded-sm transition-colors text-xs font-grotesk" aria-label="Search pages and actions">
        <span class="material-symbols-outlined text-base" aria-hidden="true">search</span>
        <kbd class="text-[11px] text-ink-soft">Ctrl&nbsp;K</kbd>
      </button>
      <a href="../index.html#contact" class="btn btn-primary btn-sm">Start a project</a>
    </div>
    <button id="mobile-menu-btn" class="md:hidden p-2 text-ink" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu">
      <span class="material-symbols-outlined text-2xl" aria-hidden="true">menu</span>
    </button>
  </div>
</nav>

<div id="mobile-menu" aria-hidden="true">
  <div class="h-full flex flex-col px-6 pt-5 pb-10">
    <div class="flex items-center justify-between">
      <a href="../index.html" class="flex items-center gap-3">
        <img src="../logo.svg" alt="" class="w-8 h-8 rounded-sm" width="32" height="32">
        <span class="font-semibold text-[17px] tracking-tight text-ink">Dalvi&nbsp;Consultancy</span>
      </a>
      <button id="mobile-menu-close" class="p-2 text-ink" aria-label="Close menu">
        <span class="material-symbols-outlined text-2xl" aria-hidden="true">close</span>
      </button>
    </div>
    <nav class="flex-1 flex flex-col justify-center gap-2" aria-label="Mobile navigation">
      <a href="../index.html#work"     class="py-3 text-4xl font-semibold tracking-tight text-ink border-t border-rule">Work</a>
      <a href="../index.html#services" class="py-3 text-4xl font-semibold tracking-tight text-ink border-t border-rule">Services</a>
      <a href="../index.html#products" class="py-3 text-4xl font-semibold tracking-tight text-ink border-t border-rule">Products</a>
      <a href="../index.html#contact"  class="py-3 text-4xl font-semibold tracking-tight text-ink border-y border-rule">Contact</a>
    </nav>
    <a href="mailto:consultancy@dalvigroup.co.in" class="meta link-under self-start mb-5">consultancy@dalvigroup.co.in</a>
    <a href="../index.html#contact" class="btn btn-primary w-full">Start a project</a>
  </div>
</div>"""


def footer_html() -> str:
    return """
<footer class="band">
  <div class="max-w-site mx-auto px-6 md:px-10 pt-16 pb-10">
    <div class="grid grid-cols-1 md:grid-cols-12 gap-10 pb-14">
      <div class="md:col-span-5 space-y-4">
        <a href="../index.html" class="flex items-center gap-3">
          <img src="../logo.svg" alt="" class="w-8 h-8 rounded-sm" width="32" height="32">
          <span class="font-semibold text-[17px] tracking-tight text-white">Dalvi&nbsp;Consultancy</span>
        </a>
        <p class="band-soft text-sm leading-relaxed max-w-[42ch]">
          Software and AI consultancy in Pune. We build digital products that do their job, and keep doing it.
        </p>
      </div>
      <nav class="md:col-span-2 flex flex-col gap-3" aria-label="Footer — services">
        <h4 class="meta !text-white/60">Services</h4>
        <a href="../index.html#services" class="text-sm link-under self-start">Web applications</a>
        <a href="../index.html#services" class="text-sm link-under self-start">Mobile apps</a>
        <a href="../index.html#services" class="text-sm link-under self-start">AI chatbots</a>
        <a href="../index.html#services" class="text-sm link-under self-start">Automation</a>
      </nav>
      <nav class="md:col-span-2 flex flex-col gap-3" aria-label="Footer — products">
        <h4 class="meta !text-white/60">Products</h4>
        <a href="rtobuddy.html" class="text-sm link-under self-start">RTO Buddy</a>
        <a href="smpg.html" class="text-sm link-under self-start">SMPG</a>
        <a href="vptc.html" class="text-sm link-under self-start">VPTC</a>
      </nav>
      <nav class="md:col-span-3 flex flex-col gap-3" aria-label="Footer — contact and social">
        <h4 class="meta !text-white/60">Get in touch</h4>
        <a href="mailto:consultancy@dalvigroup.co.in" class="text-sm link-under self-start">consultancy@dalvigroup.co.in</a>
        <a href="tel:+919511634860" class="text-sm link-under self-start">+91 95116 34860</a>
        <div class="flex items-center gap-5 pt-2">
          <a href="https://www.linkedin.com/company/dalviconsultancy" target="_blank" rel="noopener" class="text-sm link-under">LinkedIn&nbsp;↗</a>
          <a href="https://twitter.com/DalviConsultancy" target="_blank" rel="noopener" class="text-sm link-under">X&nbsp;↗</a>
          <a href="https://www.instagram.com/dalviconsultancy" target="_blank" rel="noopener" class="text-sm link-under">Instagram&nbsp;↗</a>
        </div>
      </nav>
    </div>
    <div class="border-t band-rule pt-6 flex flex-col md:flex-row items-start md:items-center justify-between gap-3">
      <p class="text-[13px] band-soft">© 2026 Dalvi Consultancy. Built in Pune, India.</p>
      <div class="flex items-center gap-6 text-[13px]">
        <a href="/llms.txt" class="band-soft link-under">llms.txt</a>
      </div>
    </div>
  </div>
</footer>

<div id="command-palette" aria-hidden="true" role="dialog" aria-modal="true" aria-label="Site search">
  <div class="absolute inset-0" onclick="toggleCommandPalette(false)"></div>
  <div class="palette-panel relative">
    <div class="flex items-center gap-3 px-4 py-3.5 border-b border-rule">
      <span class="material-symbols-outlined text-ink-soft text-xl" aria-hidden="true">search</span>
      <input type="text" id="command-palette-input" class="w-full bg-transparent text-ink border-0 outline-none placeholder:text-ink-soft text-sm focus:ring-0" placeholder="Search pages and actions…" autocomplete="off" spellcheck="false">
      <kbd class="hidden sm:inline-flex items-center px-1.5 py-0.5 text-[10px] font-grotesk text-ink-soft border border-rule rounded-sm">Esc</kbd>
    </div>
    <div id="command-palette-list" class="flex-1 overflow-y-auto py-2" role="listbox"></div>
  </div>
</div>

<script src="../scripts.js" defer></script>

<!-- Botpress Webchat -->
<script src="https://cdn.botpress.cloud/webchat/v2.2/inject.js"></script>
<script src="https://files.bpcontent.cloud/2025/01/07/14/20250107142741-XFGZV8Q8.js"></script>"""


def hero_media(d: dict) -> str:
    if d["image"]:
        return f"""
    <div class="case-media aspect-[16/9] reveal-media">
      <img src="../assets/{d["image"]}" alt="{esc(d["name"])} — {esc(d["category"].lower())} interface" width="1600" height="900" loading="eager" fetchpriority="high">
    </div>"""
    return f"""
    <div class="case-media aspect-[16/9] reveal-media flex items-center justify-center bg-cobalt-ink">
      <span class="font-grotesk font-medium text-white/90 text-3xl tracking-tight">{esc(d["name"])}</span>
    </div>"""


def features_html(d: dict) -> str:
    items = []
    for title, desc in d["features"]:
        items.append(f"""
      <div class="border-t border-rule pt-5 pb-6 reveal">
        <h3 class="font-semibold text-lg tracking-tight">{esc(title)}</h3>
        <p class="mt-2 text-ink-soft leading-relaxed">{esc(desc)}</p>
      </div>""")
    return "\n".join(items)


def faq_html(d: dict) -> str:
    if not d["faq"]:
        return ""
    rows = []
    for q, a in d["faq"]:
        rows.append(f"""
      <div class="faq-row reveal">
        <h3 class="font-semibold text-lg tracking-tight">{esc(q)}</h3>
        <p class="text-ink-soft leading-relaxed">{esc(a)}</p>
      </div>""")
    return f"""
<section class="py-20 md:py-24 border-t border-rule" aria-labelledby="faq-heading">
  <div class="max-w-site mx-auto px-6 md:px-10">
    <div class="section-head mb-10 md:mb-14">
      <p class="meta">FAQ</p>
      <h2 id="faq-heading" class="display-lg">Common questions</h2>
    </div>
    <div>{"".join(rows)}
    </div>
  </div>
</section>"""


def related_html(d: dict) -> str:
    tiles = []
    for slug in d["related"]:
        r = DATA[slug]
        if r["image"]:
            media = f"""<img src="../assets/{r["image"]}" alt="{esc(r["name"])} — {esc(r["category"].lower())}" loading="lazy" width="800" height="500">"""
        else:
            media = f"""<span class="w-full h-full flex items-center justify-center bg-cobalt-ink font-grotesk font-medium text-white/90 text-xl tracking-tight">{esc(r["name"])}</span>"""
        tiles.append(f"""
      <a href="{slug}.html" class="case-tile">
        <div class="case-media aspect-[16/10] reveal-media">{media}</div>
        <div class="case-caption">
          <span class="case-title">{esc(r["name"])}<span class="case-arrow" aria-hidden="true">↗</span></span>
          <span class="meta">{esc(r["category"])}</span>
        </div>
      </a>""")
    return "\n".join(tiles)


def cta_buttons(d: dict) -> str:
    if d["live"]:
        return f"""
        <a href="{d["live"]}" target="_blank" rel="noopener" class="btn btn-primary">Visit the live site&nbsp;↗</a>
        <a href="../index.html#contact" class="btn btn-outline">Start a project</a>"""
    return """
        <a href="../index.html#contact" class="btn btn-primary">Start a project</a>
        <a href="../index.html#work" class="btn btn-outline">More work</a>"""


PROJECT_ORDER = [
    "berrybash", "buoncibo", "dirtshack", "playverse", "milletbee",
    "boundlessgenerosity", "foodlebe", "rtobuddy", "smpg", "vptc",
]


def prev_next_html(slug: str) -> str:
    i = PROJECT_ORDER.index(slug)
    prev_slug = PROJECT_ORDER[i - 1]
    next_slug = PROJECT_ORDER[(i + 1) % len(PROJECT_ORDER)]
    prev_p, next_p = DATA[prev_slug], DATA[next_slug]
    return f"""
  <!-- Case navigation -->
  <nav class="border-t border-rule" aria-label="Case study navigation">
    <div class="max-w-site mx-auto px-6 md:px-10 grid grid-cols-2">
      <a href="{prev_slug}.html" class="group py-8 pr-6 flex flex-col gap-2">
        <span class="meta">← Previous</span>
        <span class="font-semibold text-lg md:text-2xl tracking-tight group-hover:text-cobalt transition-colors duration-200">{esc(prev_p["name"])}</span>
      </a>
      <a href="{next_slug}.html" class="group py-8 pl-6 border-l border-rule flex flex-col gap-2 items-end text-right">
        <span class="meta">Next →</span>
        <span class="font-semibold text-lg md:text-2xl tracking-tight group-hover:text-cobalt transition-colors duration-200">{esc(next_p["name"])}</span>
      </a>
    </div>
  </nav>"""


def render(slug: str, d: dict) -> str:
    jsonld = "\n".join(
        f'  <script type="application/ld+json">\n  {block}\n  </script>' for block in d["jsonld"]
    )
    about_first, about_rest = d["about"][0], d["about"][1:]
    about_rest_html = "\n".join(
        f'      <p class="mt-5 text-ink-soft leading-relaxed max-w-[62ch] reveal">{esc(p)}</p>'
        for p in about_rest
    )
    canonical = f"{SITE}/projects/{slug}.html"

    return f"""<!DOCTYPE html>
<html lang="en">

<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">

  <title>{esc(d["title"])}</title>
  <meta name="description" content="{esc(d["description"])}">
  <meta name="keywords" content="{esc(d["keywords"])}">
  <link rel="icon" href="../logo.svg" type="image/svg+xml">
  <link rel="canonical" href="{canonical}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
  <meta name="author" content="Dalvi Consultancy">
  <meta name="geo.region" content="IN-MH">
  <meta name="geo.placename" content="Pune">

  <meta property="og:title" content="{esc(d["title"])}">
  <meta property="og:description" content="{esc(d["description"])}">
  <meta property="og:image" content="{esc(d["og_image"])}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:type" content="website">

  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@DalviConsultancy">
  <meta name="twitter:creator" content="@DalviConsultancy">
  <meta name="twitter:title" content="{esc(d["title"])}">
  <meta name="twitter:description" content="{esc(d["description"])}">
  <meta name="twitter:image" content="{esc(d["og_image"])}">

{jsonld}

  <!-- Fonts: self-hosted (Archivo, Space Grotesk, Material Symbols) via styles.css -->
  <link rel="preload" href="../assets/fonts/k3kPo8UDI-1M0wlSV9XAw6lQkqWY8Q82sLydOxI.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="../assets/fonts/V8mDoQDjQSkFtoMM3T6r8E7mPbF4Cw.woff2" as="font" type="font/woff2" crossorigin>

  <link rel="stylesheet" href="../styles.css">
</head>

<body>
{nav_html()}

<main id="main" class="pt-[72px]">

  <!-- Hero -->
  <header class="max-w-site mx-auto px-6 md:px-10">
    <div class="pt-10 md:pt-14 pb-4 flex items-baseline justify-between border-b border-rule">
      <a href="../index.html#work" class="meta link-under">← All work</a>
      <p class="meta">{esc(d["kind"])} · {esc(d["category"])}</p>
    </div>

    <div class="pt-12 md:pt-16 pb-12 md:pb-16">
      <h1 class="display-xl max-w-[14ch] reveal">{esc(d["name"])}</h1>
      <div class="mt-8 grid grid-cols-1 md:grid-cols-12 gap-8">
        <p class="md:col-span-7 text-lg leading-relaxed text-ink-soft max-w-[58ch] reveal">{esc(d["tagline"])}</p>
      </div>
      <div class="mt-8 flex flex-col sm:flex-row gap-3 reveal">{cta_buttons(d)}
      </div>
    </div>

{hero_media(d)}
  </header>

  <!-- About -->
  <section class="py-20 md:py-24" aria-labelledby="about-heading">
    <div class="max-w-site mx-auto px-6 md:px-10 section-head">
      <p class="meta">About</p>
      <div>
        <h2 id="about-heading" class="sr-only">About {esc(d["name"])}</h2>
        <p class="text-xl md:text-2xl leading-relaxed tracking-tight text-ink max-w-[52ch] reveal">{esc(about_first)}</p>
{about_rest_html}
      </div>
    </div>
  </section>

  <!-- Key features -->
  <section class="py-20 md:py-24 border-t border-rule" aria-labelledby="features-heading">
    <div class="max-w-site mx-auto px-6 md:px-10">
      <div class="section-head mb-10 md:mb-14">
        <p class="meta">Capabilities</p>
        <h2 id="features-heading" class="display-lg">Key features</h2>
      </div>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-x-10">{features_html(d)}
      </div>
    </div>
  </section>
{faq_html(d)}

  <!-- CTA band -->
  <section class="band" aria-labelledby="cta-heading">
    <div class="max-w-site mx-auto px-6 md:px-10 py-16 md:py-20 grid grid-cols-1 md:grid-cols-12 gap-8 items-center">
      <div class="md:col-span-8">
        <h2 id="cta-heading" class="display-lg">Want something like this built?</h2>
        <p class="mt-4 band-soft leading-relaxed max-w-[52ch]">Tell us about the project: the problem, the users, any deadline. We reply within 24 hours.</p>
      </div>
      <div class="md:col-span-4 md:justify-self-end">
        <a href="../index.html#contact" class="btn btn-inverse">Start a project</a>
      </div>
    </div>
  </section>

  <!-- Related -->
  <section class="py-20 md:py-24" aria-labelledby="related-heading">
    <div class="max-w-site mx-auto px-6 md:px-10">
      <div class="section-head mb-10 md:mb-14">
        <p class="meta">More work</p>
        <h2 id="related-heading" class="display-lg">Also on this site</h2>
      </div>
      <div class="grid grid-cols-1 md:grid-cols-3 gap-x-6 gap-y-10">{related_html(d)}
      </div>
    </div>
  </section>
{prev_next_html(slug)}
</main>
{footer_html()}

</body>
</html>
"""


def main() -> None:
    outdir = ROOT / "projects"
    for slug, d in DATA.items():
        (outdir / f"{slug}.html").write_text(render(slug, d))
        print(f"  rendered projects/{slug}.html")
    print(f"Done: {len(DATA)} pages.")


if __name__ == "__main__":
    main()
