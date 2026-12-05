# -*- coding: utf-8 -*-
# Generuje wszystkie strony mikosokphoto.pl (PL w katalogu głównym, pozostałe języki w podfolderach).
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import *
import content_nowe  # noqa: F401  (pt, it, tr)
from content_bls import B, BLS_LANGS, TAB_ABOUT, TAB_PRIV, TABS_ARIA, GENERAL_NOTE, GENERAL_LINK_TEXT, SITE_PRIV, PLAY_URL
HL = {"pt": "pt-BR"}

# Nazwa aplikacji tak, jak tłumaczy ją sama aplikacja (klucz „Pediatria LEKI” w Ui/wwwroot/<język>.json)
APP_NAME = {"pl": "Pediatria LEKI", "en": "Paediatric DRUGS", "de": "Pädiatrie MEDIKAMENTE",
            "es": "Pediatría FÁRMACOS", "fr": "Pédiatrie MÉDICAMENTS", "uk": "Педіатрія ЛІКИ",
            "pt": "Pediatria MEDICAMENTOS", "it": "Pediatria FARMACI", "tr": "Pediatrik İLAÇLAR"}


def localize(o, name):
    if isinstance(o, str):
        return o.replace("Pediatria LEKI", name)
    if isinstance(o, list):
        return [localize(x, name) for x in o]
    if isinstance(o, tuple):
        return tuple(localize(x, name) for x in o)
    if isinstance(o, dict):
        return {k: localize(v, name) for k, v in o.items()}
    return o


for _l in LANGS:
    T[_l] = localize(T[_l], APP_NAME[_l])

OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/mikosokphoto.pl"
SITE = "https://mikosokphoto.pl/"
# Menu: Start, dwie zakładki aplikacji (Pediatria LEKI, BLS AED), Kontakt.
# Ogólna polityka prywatności strony jest tylko w stopce, żeby nie myliła się z politykami aplikacji.
ACTIVE = {"index.html": 0, "pediatria-leki.html": 1, "pediatria-leki-prywatnosc.html": 1,
          "bls-aed.html": 2, "bls-aed-prywatnosc.html": 2, "bls-aed-film.html": 2, "kontakt.html": 3, "polityka-prywatnosci.html": -1}


def nav_items(lang):
    """(plik, etykieta) dla menu. BLS AED ma strony tylko po polsku i angielsku; inne języki prowadzą do angielskiej."""
    t = T[lang]
    bls = "bls-aed.html" if lang in BLS_LANGS else "../en/bls-aed.html"
    return [("index.html", t["nav"][0]), ("pediatria-leki.html", t["nav"][1]), (bls, "BLS AED"),
            ("kontakt.html", t["nav"][2])]


def tabs(lang, about, priv, current, extra=()):
    """Zakładki wewnątrz części aplikacji: opis, polityka prywatności i ewentualne dodatkowe (plik, etykieta)."""
    out = []
    for i, (href, label) in enumerate([(about, TAB_ABOUT[lang]), (priv, TAB_PRIV[lang])] + list(extra)):
        cur = ' aria-current="page"' if i == current else ""
        out.append(f'        <a href="{href}"{cur}>{label}</a>')
    return f'      <nav class="tabs" aria-label="{TABS_ARIA[lang]}">\n' + "\n".join(out) + "\n      </nav>"


def folder(lang):
    return "" if lang == "pl" else lang + "/"


def page(lang, fname, title, desc, body, langs_avail=LANGS, theme=""):
    t = T[lang]
    up = "" if lang == "pl" else "../"
    alts = "\n".join(
        f'  <link rel="alternate" hreflang="{HL.get(l, l)}" href="{SITE}{folder(l)}{"" if fname == "index.html" else fname}">' for l in langs_avail)
    alts += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}{"" if fname == "index.html" else fname}">'
    nav = "\n".join(
        f'        <a href="{f}"{" aria-current=\"page\"" if ACTIVE[fname] == i else ""}>{label}</a>'
        for i, (f, label) in enumerate(nav_items(lang)))
    langs = "\n".join(
        f'        <a href="{up}{folder(l)}{fname}" hreflang="{HL.get(l, l)}" lang="{HL.get(l, l)}" title="{LANG_NAME[l]}"{" aria-current=\"true\"" if l == lang else ""}>{LANG_LABEL[l]}</a>'
        for l in langs_avail)
    return f"""<!DOCTYPE html>
<html lang="{HL.get(lang, lang)}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{SITE}{folder(lang)}{"" if fname == "index.html" else fname}">
{alts}
  <link rel="icon" href="{up + "img/bls-aed/favicon.png" if theme else up + "logo.svg"}" type="{"image/png" if theme else "image/svg+xml"}">
  <link rel="stylesheet" href="{up}style.css">
</head>
<body{f' class="{theme}"' if theme else ""}>
  <header>
    <div class="wrap bar">
      <a class="brand" href="index.html"><img src="{up}logo.svg" alt="">MikoSokPhoto</a>
      <nav>
{nav}
      </nav>
      <div class="langs" role="navigation" aria-label="{t["lang_aria"]}">
{langs}
      </div>
    </div>
  </header>

  <main>
    <div class="wrap">
{body}
    </div>
  </main>

  <footer>
    <div class="wrap">
      © 2026 {COMPANY} · NIP {NIP} ·
      <a href="polityka-prywatnosci.html">{SITE_PRIV[lang]}</a>
    </div>
  </footer>
</body>
</html>
"""


def sections(items):
    out = []
    for i, (h, p) in enumerate(items):
        style = ' style="margin-top:0"' if i == 0 else ""
        out.append(f'        <h2{style}>{h}</h2>\n        <p>{p}</p>')
    return "\n\n".join(out)


def app_sections(items):
    parts = []
    for i, (h, content) in enumerate(items):
        style = ' style="margin-top:0"' if i == 0 else ""
        if content and isinstance(content[0], tuple):
            lis = "\n".join(f"          <li><strong>{a}</strong> – {b}</li>" for a, b in content)
            parts.append(f"        <h2{style}>{h}</h2>\n        <ul>\n{lis}\n        </ul>")
        else:
            ps = "\n".join(f"        <p>{p}</p>" for p in content)
            parts.append(f"        <h2{style}>{h}</h2>\n{ps}")
    return "\n\n".join(parts)


def build(lang):
    t = T[lang]
    up = "" if lang == "pl" else "../"
    files = {}

    files["index.html"] = page(lang, "index.html", t["home_title"], t["home_desc"], f"""      <section class="hero">
        <img src="{up}logo.svg" alt="{t["logo_alt"]}">
        <h1>MikoSokPhoto</h1>
        <p>{t["home_sub"]}</p>
        <div class="buttons">
          <a class="button" href="pediatria-leki.html">{APP_NAME[lang]}</a>
          <a class="button" href="{nav_items(lang)[2][0]}">BLS AED</a>
          <a class="button" href="kontakt.html">{t["nav"][2]}</a>
        </div>
      </section>""")

    L = t["labels"]
    files["kontakt.html"] = page(lang, "kontakt.html", t["contact_title"], t["contact_desc"], f"""      <h1>{t["contact_h1"]}</h1>
      <div class="card">
        <dl>
          <dt>{L[0]}</dt>
          <dd>{COMPANY}</dd>
          <dt>{L[1]}</dt>
          <dd>{STREET}<br>{CITY}, {t["country"]}</dd>
          <dt>{L[2]}</dt>
          <dd>{NIP}</dd>
          <dt>{L[3]}</dt>
          <dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
          <dt>{L[4]}</dt>
          <dd><a href="tel:{PHONE_HREF}">{PHONE}</a></dd>
        </dl>
      </div>""")

    bls_priv = "bls-aed-prywatnosc.html" if lang in BLS_LANGS else "../en/bls-aed-prywatnosc.html"
    priv = list(t["priv"])
    h5, p5 = priv[4]
    priv[4] = (h5, p5 + " " + GENERAL_NOTE[lang].format(link=f'<a href="{bls_priv}">{GENERAL_LINK_TEXT[lang]}</a>'))
    files["polityka-prywatnosci.html"] = page(lang, "polityka-prywatnosci.html", t["priv_title"], t["priv_desc"], f"""      <h1>{t["priv_h1"]}</h1>
      <p>{t["priv_date"]}</p>
      <div class="card">
{sections(priv)}
      </div>""")

    files["pediatria-leki.html"] = page(lang, "pediatria-leki.html", t["app_title"], t["app_desc"], f"""      <h1>{APP_NAME[lang]}</h1>
      <p class="lead">{t["app_lead"]}</p>
{tabs(lang, "pediatria-leki.html", "pediatria-leki-prywatnosc.html", 0)}

      <div class="notice">
        {t["app_notice"]}
      </div>

      <div class="card">
{app_sections(t["app_sections"])}
      </div>""")

    files["pediatria-leki-prywatnosc.html"] = page(lang, "pediatria-leki-prywatnosc.html", t["ap_title"], t["ap_desc"], f"""      <h1>{t["ap_h1"]}</h1>
{tabs(lang, "pediatria-leki.html", "pediatria-leki-prywatnosc.html", 1)}
      <p>{t["ap_version"]} <code>pl.pediatrialeki.mobile</code></p>
      <div class="card">
{sections(t["ap"])}
        <p>{t["ap_publisher"]}: <strong>{COMPANY}</strong>, {STREET}, {CITY}, NIP {NIP} · {t["ap_contact"]}: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>""")

    if lang in BLS_LANGS:
        b = B[lang]
        film_tab = [("bls-aed-film.html", b["film_tab"])]
        shots = "\n".join(
            f'        <figure><img src="{up}img/bls-aed/{f}" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>'
            for f, c in b["shots"])
        files["bls-aed.html"] = page(lang, "bls-aed.html", b["title"], b["desc"], f"""      <section class="app-hero">
        <img class="app-icon" src="{up}img/bls-aed/ikona.png" alt="{b["icon_alt"]}" width="128" height="128">
        <div>
          <h1>BLS AED</h1>
          <p class="tagline">{b["tagline"]}</p>
          <p class="lead">{b["lead"]}</p>
        </div>
      </section>
{tabs(lang, "bls-aed.html", "bls-aed-prywatnosc.html", 0, film_tab)}

      <div class="notice">
        {b["notice"]}
      </div>

      <div class="get-app card">
        <a href="{PLAY_URL}"><img src="{up}img/bls-aed/qr-google-play.svg" alt="{b["qr_alt"]}" width="160" height="160"></a>
        <div>
          <h2 style="margin-top:0">{b["play_soon"]}</h2>
          <p>{b["qr_caption"]}</p>
          <p><code>pl.blsaed.app</code></p>
        </div>
      </div>

      <h2>{b["shots_h"]}</h2>
      <div class="shots">
{shots}
      </div>

      <div class="card">
{app_sections(b["sections"])}
      </div>""", BLS_LANGS, "bls")
        files["bls-aed-film.html"] = page(lang, "bls-aed-film.html", b["film_title"], b["film_desc"], f"""      <h1>{b["video_h"]}</h1>
{tabs(lang, "bls-aed.html", "bls-aed-prywatnosc.html", 2, film_tab)}
      <p class="lead" style="margin-top:18px">{b["video_caption"]}</p>
      <figure class="video">
        <video controls muted playsinline preload="metadata" poster="{up}img/bls-aed/metronom-plakat.jpg" width="1080" height="2400">
          <source src="{up}img/bls-aed/metronom-bls-aed.mp4" type="video/mp4">
        </video>
      </figure>
      <p><a href="{up}img/bls-aed/metronom-bls-aed.mp4">{b["film_link"]}</a></p>""", BLS_LANGS, "bls")
        files["bls-aed-prywatnosc.html"] = page(lang, "bls-aed-prywatnosc.html", b["p_title"], b["p_desc"], f"""      <h1>{b["p_h1"]}</h1>
{tabs(lang, "bls-aed.html", "bls-aed-prywatnosc.html", 1, film_tab)}
      <p>{b["p_version"]} <code>pl.blsaed.app</code></p>
      <div class="card">
{sections(b["p"])}
        <p>{b["publisher"]}: <strong>{COMPANY}</strong>, {STREET}, {CITY}, NIP {NIP} · {b["contact"]}: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>""", BLS_LANGS, "bls")

    d = os.path.join(OUT, folder(lang))
    os.makedirs(d, exist_ok=True)
    for f, html in files.items():
        with open(os.path.join(d, f), "w", encoding="utf-8") as fh:
            fh.write(html)


for l in LANGS:
    build(l)
print("OK", OUT)
