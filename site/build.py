"""Regenerate the static, multilingual GitHub Pages site with python3 site/build.py."""

import json
import posixpath
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path
from urllib.parse import quote, urlencode

SOURCE = Path(__file__).resolve().parent
DOCS = SOURCE.parent / "docs"
BASE = "https://slowmorningbear.github.io/awesome-clinpharm-pmx/"
REPO = "https://github.com/SlowMorningBear/awesome-clinpharm-pmx"
BRAND = "Awesome ClinPharm & PMx"

LOCALES = json.loads((SOURCE / "locales.json").read_text(encoding="utf-8"))
GUIDES = json.loads((SOURCE / "guides.json").read_text(encoding="utf-8"))
RESOURCES = json.loads((SOURCE / "sources.json").read_text(encoding="utf-8"))
TOPICS = {
    "pop": "poppk-tools",
    "nca": "nca-bioequivalence",
    "pbpk": "pbpk-ddi",
    "tdm": "precision-dosing-tdm",
    "response": "exposure-response-dose-finding",
    "datasets": "open-pk-datasets",
    "data": "poppk-data-preparation",
    "diagnostics": "poppk-diagnostics",
}
RELATED = {
    "pop": ["data", "diagnostics"],
    "nca": ["data", "pbpk"],
    "pbpk": ["pop", "datasets"],
    "tdm": ["pop", "diagnostics"],
    "response": ["pop", "diagnostics"],
    "datasets": ["data", "pop"],
    "data": ["datasets", "diagnostics"],
    "diagnostics": ["pop", "data"],
}


def route(language, page="home"):
    prefix = "" if language == "en" else f"{language}/"
    if page == "home":
        return prefix
    if page == "library":
        return f"{prefix}resources/"
    return f"{prefix}guides/{TOPICS[page]}/"


def relative(current, target):
    return posixpath.relpath(target or ".", current or ".") + "/"


def catalog_url(language, topic=None):
    url = f"{REPO}/blob/main/README.zh-CN.md" if language == "zh" else REPO
    if topic:
        catalog_locale = LOCALES["zh" if language == "zh" else "en"]
        return f"{url}#{quote(catalog_locale['topics_data'][topic][2])}"
    return url


def link(href, label, class_name=None):
    css = f' class="{class_name}"' if class_name else ""
    return f'<a{css} href="{escape(href)}">{escape(label)}</a>'


def layout(language, page, title, description, main):
    locale = LOCALES[language]
    current = route(language, page)
    home = relative(current, route(language))
    root = relative(current, "")
    canonical = BASE + current
    alternates, language_links = [], []
    for option, translation in LOCALES.items():
        lang = translation["lang"]
        alternate = route(option, page)
        selected = ' aria-current="page"' if option == language else ""
        alternates.append(f'<link rel="alternate" hreflang="{lang}" href="{BASE}{alternate}">')
        language_links.append(
            f'<a href="{relative(current, alternate)}" lang="{lang}" hreflang="{lang}"{selected}>'
            f'{translation["language"]}</a>'
        )
    alternates.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}{route("en", page)}">')
    alternate_html = "\n  ".join(alternates)
    language_html = "\n        ".join(language_links)
    guides_current = ' aria-current="true"' if page in TOPICS else ""
    library_current = ' aria-current="page"' if page == "library" else ""
    script = f'\n  <script src="{root}resources.js" defer></script>' if page == "library" else ""
    return f"""<!doctype html>
<html lang="{locale["lang"]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} | {escape(BRAND)}</title>
  <meta name="description" content="{escape(description)}">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:type" content="{'article' if page in TOPICS else 'website'}">
  <meta property="og:site_name" content="{escape(BRAND)}">
  <meta property="og:image" content="{BASE}assets/lab.webp">
  <link rel="canonical" href="{canonical}">
  {alternate_html}
  <link rel="stylesheet" href="{root}styles.css">{script}
</head>
<body>
  <a class="skip" href="#content">{locale["skip"]}</a>
  <header class="site-header">
    <div class="shell header-inner">
      <a class="brand" href="{home}">
        <span class="brand-mark" aria-hidden="true">+</span>
        <span>{escape(BRAND)}</span>
      </a>
      <nav class="primary-nav" aria-label="{locale["navigation"]}">
        <a href="{home}#guides"{guides_current}>{locale["guides"]}</a>
        <a href="{relative(current, route(language, "library"))}"{library_current}>{locale["library"]}</a>
        <a href="{catalog_url(language)}">GitHub <span aria-hidden="true">↗</span></a>
      </nav>
      <nav class="languages" aria-label="{locale["languages"]}">
        {language_html}
      </nav>
    </div>
  </header>
  {main}
  <footer class="site-footer">
    <div class="shell footer-inner">
      <div><strong>{escape(BRAND)}</strong><p>{escape(locale["footer"])}</p></div>
      {link(catalog_url(language), locale["catalog"], "text-link")}
    </div>
  </footer>
</body>
</html>
"""


def home_page(language):
    locale = LOCALES[language]
    current = route(language)
    title, description = locale["title"], locale["intro"]
    root = relative(current, "")
    library = relative(current, route(language, "library"))
    cards = []
    for topic in TOPICS:
        data = GUIDES[language][topic]
        label, summary, _, _ = locale["topics_data"][topic]
        target = relative(current, route(language, topic))
        cards.append(f"""<li class="guide-card topic-{topic}">
          <p class="topic-name">{escape(label)}</p>
          <h3>{link(target, data["title"])}</h3>
          <p class="summary">{escape(summary)}</p>
          <span class="card-arrow" aria-hidden="true">↗</span>
        </li>""")
    card_html = "\n        ".join(cards)
    paths = []
    for heading, description_text, topics in locale["project_paths"]:
        links = "\n              ".join(
            f'<li>{link(relative(current, route(language, topic)) + "#toolchain", locale["topics_data"][topic][0])}</li>'
            for topic in topics
        )
        paths.append(f"""<div class="decision">
          <h3>{escape(heading)}</h3>
          <p>{escape(description_text)}</p>
          <ol class="path-links">
            {links}
          </ol>
        </div>""")
    paths_html = "\n        ".join(paths)
    main = f"""<main id="content" class="shell">
    <section class="home-hero" aria-labelledby="home-title">
      <div class="hero-copy">
        <h1 id="home-title">{escape(title)}</h1>
        <p>{escape(description)}</p>
        <div class="hero-actions">
          {link("#paths", locale["browse"], "button button-mint")}
          {link(library, locale["library"], "button button-outline")}
        </div>
      </div>
      <div class="hero-image" aria-hidden="true">
        <img src="{root}assets/lab.webp" alt="" width="1260" height="840" fetchpriority="high">
      </div>
    </section>
    <section class="project-paths" id="paths" aria-labelledby="paths-title">
      <div class="section-heading">
        <h2 id="paths-title">{locale["paths_title"]}</h2>
      </div>
      <div class="path-grid">
        {paths_html}
      </div>
    </section>
    <section class="home-guides" id="guides" aria-labelledby="guide-title">
      <div class="section-heading">
        <h2 id="guide-title">{locale["topics"]}</h2>
        <p>{locale["topics_intro"]}</p>
      </div>
      <ul class="guide-grid">
        {card_html}
      </ul>
    </section>
    <section class="catalog-panel" aria-labelledby="catalog-title">
      <div>
        <h2 id="catalog-title">{locale["our_catalog"]}</h2>
        <p>{locale["catalog_intro"]}</p>
      </div>
      {link(catalog_url(language), locale["catalog"], "button button-dark")}
    </section>
  </main>"""
    return layout(language, "home", title, description, main)


def breadcrumbs(locale, home, current):
    return f"""<nav class="breadcrumbs" aria-label="{locale["breadcrumb"]}">
      {link(home, locale["home"])} <span aria-hidden="true">/</span> <span aria-current="page">{escape(current)}</span>
    </nav>"""


def comparison_table(data, locale):
    heads = "\n                ".join(f'<th scope="col" role="columnheader">{item}</th>' for item in locale["columns"])
    use, check = locale["columns"][1:]
    rows = []
    for key, task, concern in data["rows"]:
        name, href = RESOURCES[key][:2]
        rows.append(f"""<tr role="row">
              <th scope="row" role="rowheader">{link(href, name)}</th>
              <td role="cell"><span class="cell-label" aria-hidden="true">{use}</span>{escape(task)}</td>
              <td role="cell"><span class="cell-label" aria-hidden="true">{check}</span>{escape(concern)}</td>
            </tr>""")
    row_html = "\n            ".join(rows)
    return f"""<table role="table" aria-labelledby="resources-title">
            <thead role="rowgroup">
              <tr role="row">
                {heads}
              </tr>
            </thead>
            <tbody role="rowgroup">
            {row_html}
            </tbody>
          </table>"""


def workflow_steps(data, locale):
    markup = []
    for title, details, output, resources in data["toolchain"]:
        sources = []
        for key in resources:
            name, homepage, *documentation = RESOURCES[key]
            sources.append(link(documentation[0] if documentation else homepage, name))
        markup.append(f"""<li>
              <h3>{escape(title)}</h3>
              <p>{escape(details)}</p>
              <p class="handoff"><strong>{locale["outputs"]}</strong> {escape(output)}</p>
              <p class="step-sources">{" · ".join(sources)}</p>
            </li>""")
    return "\n            ".join(markup)


def guide_page(language, topic):
    locale = LOCALES[language]
    data = GUIDES[language][topic]
    current = route(language, topic)
    home = relative(current, route(language))
    library = relative(current, route(language, "library")) + "?" + urlencode({"topic": topic})
    name, _, _, starts = locale["topics_data"][topic]
    toc_links = (
        ("#start", locale["choose"]),
        ("#toolchain", locale["toolchain"]),
        ("#example", locale["example"]),
        ("#resources", data["h2"]),
        ("#workflow", data["checksTitle"]),
    )
    toc_html = "\n          ".join(f"<li>{link(href, title)}</li>" for href, title in toc_links)
    starts_html = "\n            ".join(
        f'<div class="decision"><dt>{escape(question)}</dt><dd>{escape(answer)}</dd></div>'
        for question, answer in starts
    )
    checks_html = "\n            ".join(f"<li>{escape(check)}</li>" for check in data["checks"])
    example_title, setup, expected = data["example"]
    related_html = "\n          ".join(
        f'<li>{link(relative(current, route(language, key)), GUIDES[language][key]["title"])}</li>'
        for key in RELATED[topic]
    )
    main = f"""<main id="content" class="shell inner-page">
    {breadcrumbs(locale, home, name)}
    <header class="page-hero guide-hero topic-{topic}">
      <p class="topic-name">{escape(name)}</p>
      <h1>{escape(data["title"])}</h1>
      <p class="lead">{escape(data["lead"])}</p>
    </header>
    <div class="article-layout">
      <aside class="page-aside">
        <nav aria-labelledby="toc-title">
          <h2 id="toc-title">{locale["on_page"]}</h2>
          <ul>
          {toc_html}
          </ul>
        </nav>
        {link(library, locale["view_resources"], "text-link")}
      </aside>
      <article>
        <section id="start" class="guide-section" aria-labelledby="start-title">
          <h2 id="start-title">{locale["choose"]}</h2>
          <dl class="decision-grid">
            {starts_html}
          </dl>
        </section>
        <section id="toolchain" class="guide-section" aria-labelledby="toolchain-title">
          <h2 id="toolchain-title">{locale["toolchain"]}</h2>
          <ol class="toolchain">
            {workflow_steps(data, locale)}
          </ol>
        </section>
        <section id="example" class="guide-section worked-example" aria-labelledby="example-title">
          <h2 id="example-title">{locale["example"]}</h2>
          <h3>{escape(example_title)}</h3>
          <dl>
            <dt>{locale["example_setup"]}</dt>
            <dd>{escape(setup)}</dd>
            <dt>{locale["example_check"]}</dt>
            <dd>{escape(expected)}</dd>
          </dl>
        </section>
        <section id="resources" class="guide-section" aria-labelledby="resources-title">
          <h2 id="resources-title">{escape(data["h2"])}</h2>
          {comparison_table(data, locale)}
        </section>
        <section id="workflow" class="guide-section workflow" aria-labelledby="workflow-title">
          <h2 id="workflow-title">{escape(data["checksTitle"])}</h2>
          <ol>
            {checks_html}
          </ol>
          <p>{link(catalog_url(language, topic), data["next"], "text-link")}</p>
        </section>
        <nav class="guide-section related" aria-labelledby="related-title">
          <h2 id="related-title">{locale["related"]}</h2>
          <ul>
          {related_html}
          </ul>
        </nav>
      </article>
    </div>
  </main>"""
    return layout(language, topic, data["title"], data["lead"], main)


def library_page(language):
    locale = LOCALES[language]
    current = route(language, "library")
    title, description = locale["library"], locale["library_intro"]
    options = "\n          ".join(f'<option value="{key}">{escape(locale["topics_data"][key][0])}</option>' for key in TOPICS)
    cards = []
    workflow_links = []
    for topic in TOPICS:
        label = locale["topics_data"][topic][0]
        guide = relative(current, route(language, topic))
        workflow_links.append(f'<li>{link(guide + "#toolchain", label)}</li>')
        for key, task, details in GUIDES[language][topic]["rows"]:
            name, href = RESOURCES[key][:2]
            cards.append(f"""<li class="resource-card topic-{topic}" data-topic="{topic}" data-source="{escape(href)}">
          <p class="topic-name">{link(guide, label)}</p>
          <h3><a href="{escape(href)}">{escape(name)} <span aria-hidden="true">↗</span></a></h3>
          <p class="resource-task">{escape(task)}</p>
          <p class="resource-details">{escape(details)}</p>
        </li>""")
    card_html = "\n        ".join(cards)
    workflow_links_html = "\n        ".join(workflow_links)
    main = f"""<main id="content" class="shell inner-page">
    {breadcrumbs(locale, relative(current, route(language)), title)}
    <header class="page-hero library-hero">
      <h1>{escape(title)}</h1>
      <p class="lead">{escape(description)}</p>
    </header>
    <section class="library-paths" aria-labelledby="library-paths-title">
      <h2 id="library-paths-title">{locale["library_paths_title"]}</h2>
      <p>{locale["library_paths_intro"]}</p>
      <ul class="workflow-links">
        {workflow_links_html}
      </ul>
    </section>
    <section class="library" aria-labelledby="library-results-title">
      <h2 id="library-results-title">{locale["library_results"]}</h2>
      <form class="filters" id="resource-filters" hidden>
        <div class="filter-field">
          <label for="query">{locale["search"]}</label>
          <input id="query" name="q" type="search" maxlength="200" placeholder="{locale["placeholder"]}" autocomplete="off">
        </div>
        <div class="filter-field">
          <label for="topic">{locale["filter"]}</label>
          <select id="topic" name="topic">
            <option value="">{locale["all"]}</option>
            {options}
          </select>
        </div>
        <button class="button button-secondary" type="reset">{locale["clear"]}</button>
      </form>
      <p class="result-count" id="resource-count" aria-live="polite" aria-atomic="true" data-template="{locale["count"]}" data-singular="{locale.get("count_one", locale["count"])}">{locale["count"].format(count=len(cards))}</p>
      <p class="empty" id="resource-empty" hidden>{locale["empty"]}</p>
      <ul class="resource-grid" id="resource-results">
        {card_html}
      </ul>
      <p class="library-catalog">{link(catalog_url(language), locale["index_cta"], "text-link")}</p>
    </section>
  </main>"""
    return layout(language, "library", title, description, main)


def build():
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for language in LOCALES:
        pages = {"home": home_page(language), "library": library_page(language)}
        pages.update((topic, guide_page(language, topic)) for topic in TOPICS)
        for page, markup in pages.items():
            path = route(language, page)
            destination = DOCS / path / "index.html"
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(markup, encoding="utf-8")
            item = ET.SubElement(sitemap, "url")
            ET.SubElement(item, "loc").text = BASE + path

    ET.indent(sitemap, space="  ")
    ET.ElementTree(sitemap).write(DOCS / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    (DOCS / ".nojekyll").touch()


if __name__ == "__main__":
    build()
