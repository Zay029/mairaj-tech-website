#!/usr/bin/env python3
"""Static site generator for mairajtech website.  Usage:  python3 build.py   (SITE_URL=https://yourdomain.com python3 build.py)
Output goes to ./dist  - upload the *contents* of dist to your web host's public_html."""
import json, os, re, shutil, hashlib, subprocess, datetime, html, sys
from urllib.parse import quote
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC, DIST = f"{ROOT}/src", f"{ROOT}/dist"
cfg = json.load(open(f"{ROOT}/site.json"))
SITE = os.environ.get("SITE_URL", cfg["site_url"]).rstrip("/")
HOST = re.sub(r"^https?://", "", SITE)
TODAY = datetime.date.today().isoformat()
BRAND = cfg["brand"]
PLACEHOLDER = "YOUR-DOMAIN" in SITE
if PLACEHOLDER:
    print("WARNING: site_url is still the placeholder. Set it in site.json or SITE_URL=... before going live.")

esc = html.escape
def plain(s): return html.unescape(re.sub(r"<[^>]+>", "", s))
def lc(n): return n if "ERP" in n else n.lower()
def wa(msg): return f"https://wa.me/{cfg['whatsapp_number']}?text={quote(msg)}"
def url(path): return SITE + path

# ------------------------------------------------------------------ assets
def build_assets():
    if os.path.exists(DIST): shutil.rmtree(DIST)
    os.makedirs(f"{DIST}/assets/css"); os.makedirs(f"{DIST}/assets/js"); os.makedirs(f"{DIST}/assets/fonts")
    shutil.copytree(f"{SRC}/img", f"{DIST}/assets/img")
    shutil.copy(f"{SRC}/fonts/inter-latin.woff2", f"{DIST}/assets/fonts/inter-latin.woff2")
    # favicon.ico must live at the site root (browsers request /favicon.ico automatically)
    shutil.copy(f"{SRC}/img/favicon.ico", f"{DIST}/favicon.ico")
    css = open(f"{SRC}/style.orig.css").read()
    lines = [l for l in css.split("\n") if not (l.startswith(".preloader{") or l.startswith("@keyframes loaderOrbit") or l.startswith("@media(prefers-reduced-motion:reduce){.loader-ring"))]
    css = "\n".join(lines) + "\n" + open(f"{SRC}/extra.css").read()
    tmp = f"{ROOT}/.tmp.css"; open(tmp, "w").write(css)
    cli = os.environ.get("LIGHTNINGCSS") or shutil.which("lightningcss")
    if cli:
        subprocess.run([cli, "--minify", tmp, "-o", f"{tmp}.min"], check=True)
        css = open(f"{tmp}.min").read(); os.remove(f"{tmp}.min")
    else:
        css = re.sub(r"/\*.*?\*/", "", css, flags=re.S); css = re.sub(r"\s+", " ", css)
    os.remove(tmp)
    h = hashlib.md5(css.encode()).hexdigest()[:8]
    open(f"{DIST}/assets/css/site.{h}.css", "w").write(css)
    js = open(f"{SRC}/site.js").read(); hj = hashlib.md5(js.encode()).hexdigest()[:8]
    open(f"{DIST}/assets/js/site.{hj}.js", "w").write(js)
    return f"/assets/css/site.{h}.css", f"/assets/js/site.{hj}.js"

CSS_URL, JS_URL = build_assets()
_dims = {}
def dims(file):
    if file not in _dims: _dims[file] = Image.open(f"{SRC}/img/{file}").size
    return _dims[file]

def pic(name, widths, alt, sizes, cls="", lazy=True, prio=False):
    big = max(widths); w, h = dims(f"{name}-{big}.webp")
    srcset = ", ".join(f"/assets/img/{name}-{x}.webp {x}w" for x in sorted(widths))
    a = f' class="{cls}"' if cls else ""
    load = ' fetchpriority="high" decoding="async"' if prio else (' loading="lazy" decoding="async"' if lazy else "")
    return f'<img{a} src="/assets/img/{name}-{big}.webp" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="{esc(alt)}"{load}>'

# ------------------------------------------------------------------ shared pieces
NAV = [("Home", "/"), ("Services", "/services/"), ("Portfolio", "/portfolio/"), ("Industries", "/industries/"), ("About", "/about/"), ("Contact", "/contact/")]
SOCIAL_LABELS = {"facebook": "Facebook", "instagram": "Instagram", "linkedin": "LinkedIn", "youtube": "YouTube"}
SOCIALS = {k: v for k, v in cfg["social"].items() if v.startswith("https://")}

def header(path):
    def cur(p): return (path == "/") if p == "/" else path.startswith(p)
    links = "".join(f'<a href="{p}"{" class=active aria-current=page" if cur(p) else ""}>{n}</a>' for n, p in NAV)
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header" id="top">
<a class="brand" href="/" aria-label="{BRAND} home">{pic("mairaj-tech-mark", [200, 400], BRAND + " logo", "94px", lazy=False)}</a>
<button class="menu-toggle" type="button" aria-label="Open navigation" aria-expanded="false" aria-controls="main-nav"><span></span><span></span><span></span></button>
<nav class="main-nav" id="main-nav" aria-label="Main navigation">{links}</nav>
<div class="header-actions"><button class="icon-btn theme-toggle" type="button" aria-label="Toggle light and dark theme" title="Toggle theme">☼</button>
<a class="header-cta" href="{wa("Hello Mairaj Tech, I would like to discuss a project.")}" target="_blank" rel="noopener noreferrer">Let's Talk <span aria-hidden="true">↗</span></a></div>
</header>'''

def footer():
    svc = "".join(f'<li><a href="/services/{s["slug"]}/">{s["name"]}</a></li>' for s in C.SERVICES)
    soc = "".join(f'<li><a href="{u}" target="_blank" rel="noopener noreferrer me">{SOCIAL_LABELS[k]}</a></li>' for k, u in SOCIALS.items())
    return f'''<footer class="footer"><div class="section-wrap">
<div class="footer-grid">
<div><a class="brand-foot" href="/" aria-label="{BRAND} home">{pic("mairaj-tech-logo", [515], BRAND + " Software House logo", "180px")}</a><p>{BRAND} is a software house in {cfg["country"]} building custom software, websites, mobile apps and ERP solutions.</p></div>
<div><h2>Services</h2><ul>{svc}</ul></div>
<div><h2>Company</h2><ul><li><a href="/about/">About us</a></li><li><a href="/portfolio/">Portfolio</a></li><li><a href="/portfolio/machine-management-erp/">Machine Management ERP</a></li><li><a href="/industries/">Industries</a></li><li><a href="/contact/">Contact</a></li></ul></div>
<div><h2>Get in touch</h2><ul><li><a href="tel:{cfg["phone_e164"]}">Call {cfg["phone_display"]}</a></li><li><a href="{wa("Hello Mairaj Tech, I have a project inquiry.")}" target="_blank" rel="noopener noreferrer">WhatsApp</a></li>{soc}</ul></div>
</div>
<div class="footer-bottom"><span>© <span id="year">{TODAY[:4]}</span> {cfg["legal_name"]}. All rights reserved.</span><a href="#top">Back to top ↑</a></div>
</div></footer>
<a class="wa-float" href="{wa("Hello Mairaj Tech, I would like to discuss a project.")}" target="_blank" rel="noopener noreferrer" aria-label="Chat with us on WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.04 2a9.9 9.9 0 0 0-8.5 14.9L2 22l5.25-1.38A9.9 9.9 0 1 0 12.04 2zm0 18.1a8.2 8.2 0 0 1-4.2-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 1 1 7 3.86zm4.5-6.1c-.25-.12-1.46-.72-1.69-.8-.23-.09-.39-.12-.56.12-.16.25-.64.8-.78.97-.14.16-.29.19-.54.06-.25-.12-1.05-.39-2-1.24-.74-.66-1.24-1.47-1.38-1.72-.15-.25-.02-.38.1-.5.11-.11.25-.29.37-.44.12-.14.16-.25.25-.41.08-.17.04-.31-.02-.44-.06-.12-.56-1.35-.77-1.85-.2-.48-.4-.42-.56-.42h-.47c-.16 0-.43.06-.65.31-.23.25-.86.84-.86 2.05s.88 2.38 1 2.55c.12.16 1.73 2.64 4.2 3.7.59.26 1.05.41 1.41.52.59.19 1.13.16 1.55.1.47-.07 1.46-.6 1.66-1.17.2-.58.2-1.07.14-1.17-.06-.1-.23-.16-.47-.29z"/></svg><span>WhatsApp us</span></a>'''

def crumbs_html(crumbs):
    items = "".join(f'<li><a href="{p}">{n}</a></li>' for n, p in crumbs[:-1]) + f'<li aria-current="page">{crumbs[-1][0]}</li>'
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>{items}</ol></nav>'

def author_box(heading="Written and reviewed by"):
    a = cfg["author"]; initials = "".join(w[0] for w in a["name"].split()[:2]).upper()
    name = esc(a["name"])
    if a.get("url"): name = f'<a href="{esc(a["url"])}" rel="author">{name}</a>'
    return f'''<aside class="author-box" aria-label="About the author"><div class="avatar" aria-hidden="true">{esc(initials)}</div>
<div><p class="by">{heading.upper()}</p><h2>{name}</h2><p class="role">{esc(a["job_title"])}, {BRAND}</p><p class="bio">{esc(a["bio"])}</p></div></aside>'''

def eyebrow(t): return f'<p class="eyebrow"><span></span> {t}</p>'

def faq_html(faqs, heading="Frequently asked questions"):
    items = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs)
    return f'<section class="content-block"><h2>{heading}</h2><div class="faq">{items}</div></section>'

def cta_panel(title="Let's build<br><em>something great.</em>", text="Tell us what you are planning. Let's explore how the right technology can help.", msg="Hello Mairaj Tech, I have a project inquiry."):
    return f'''<section class="contact-section" aria-labelledby="cta-h"><div class="contact-panel"><div>{eyebrow("HAVE A PROJECT IN MIND?")}<h2 id="cta-h">{title}</h2><p>{text}</p></div>
<div class="hero-actions" style="position:relative;z-index:1"><a class="btn btn-primary" href="{wa(msg)}" target="_blank" rel="noopener noreferrer">Start a Conversation <span aria-hidden="true">↗</span></a><a class="btn btn-outline" style="margin-top:0" href="/contact/">Contact page</a></div><div class="contact-watermark" aria-hidden="true">MT</div></div></section>'''

def featured_project(link=True):
    m = "".join(f'<div><b>{i+1:02d}</b><span>{t}</span></div>' for i, t in enumerate(C.ERP_MODULES))
    imgs = (pic("machine-erp-dashboard-1", [640, 1280], "Machine Management ERP dashboard showing machine status, spare parts inventory, maintenance and QA metrics", "(max-width:950px) 90vw, 560px", "featured-main-image") + '<div class="project-image-strip">'
            + pic("machine-erp-dashboard-2", [640], "Machine Management ERP quality assurance charts and inventory reports", "280px")
            + pic("machine-erp-dashboard-3", [640], "Machine Management ERP stock, preventive maintenance and QA tables", "280px") + "</div>")
    more = '<a class="text-link" href="/portfolio/machine-management-erp/" style="margin-left:22px">Read the case study <span aria-hidden="true">→</span></a>' if link else ""
    return f'''<article class="featured-project"><div class="featured-project-media">{imgs}</div>
<div class="featured-project-copy"><div class="project-kicker"><span>FEATURED PROJECT</span><span>INDUSTRIAL ERP</span></div>
<h3>Machine Management ERP</h3><p class="project-subtitle">Sewing Machine Management System for Apparel &amp; Manufacturing Operations</p>
<p class="project-description">A centralized ERP solution designed to help factories manage sewing machine assets, spare parts, preventive maintenance, breakdowns and quality assurance from one dashboard.</p>
<div class="project-tags"><span>Manufacturing</span><span>Apparel &amp; Garments</span><span>Industrial Maintenance</span><span>Inventory Control</span></div>
<div class="project-modules">{m}</div>
<div class="hero-actions"><a class="btn btn-primary project-cta" href="{wa("Hello Mairaj Tech, I am interested in a Machine Management ERP for my factory.")}" target="_blank" rel="noopener noreferrer">Request a Similar ERP <span aria-hidden="true">↗</span></a>{more}</div></div></article>'''

# ------------------------------------------------------------------ pages
PAGES = []
def page(path, title, desc, body, crumbs=None, ptype="WebPage", extra=None, og_type="website", canonical=True, preload=None, in_sitemap=True):
    assert len(title) <= 60, (path, len(title), title)
    assert 70 <= len(desc) <= 165, (path, len(desc), desc)
    PAGES.append(dict(path=path, title=title, desc=desc, body=body, crumbs=crumbs or [("Home", "/")], ptype=ptype, extra=extra or [], og_type=og_type, canonical=canonical, preload=preload, sitemap=in_sitemap))

def inner(crumbs, eyebrow_t, h1, lead, actions, blocks):
    return f'''<main id="main"><div class="section-wrap">{crumbs_html(crumbs)}
<header class="page-hero">{eyebrow(eyebrow_t)}<h1>{h1}</h1><p class="lead">{lead}</p><div class="hero-actions">{actions}</div></header>
{blocks}</div></main>'''

# ---- Home
home_services = "".join(f'''<article class="service-card{" featured" if i == 1 else ""}"><div class="service-top"><span class="service-number">{s["num"]} / 04</span><span class="service-icon" aria-hidden="true">{s["icon"]}</span></div><h3>{s["name"]}</h3><p>{s["short"]}</p><a href="/services/{s["slug"]}/">Explore {lc(s["name"])} <span aria-hidden="true">↗</span></a></article>''' for i, s in enumerate(C.SERVICES))
home_ind = "".join(f'<article><span>{i+1:02d}</span><h3>{n}</h3><p>{d}</p></article>' for i, (n, d, _) in enumerate(C.INDUSTRIES))
home_proc = "".join(f"<div><b>{i+1:02d}</b><h3>{n}</h3><p>{d}</p></div>" for i, (n, d) in enumerate(C.PROCESS))
hero_img = pic("mairaj-tech-logo", [515, 768], "Mairaj Tech Software House logo with MT monogram", "(max-width:760px) 92vw, 515px", lazy=False, prio=True)
ticker = "".join(f"<span>{t}</span><b>✦</b>" for t in ["SOFTWARE DEVELOPMENT", "WEB EXPERIENCES", "MOBILE APPLICATIONS", "ERP SOLUTIONS"] * 2)
home_body = f'''<main id="main">
<section class="hero section-wrap"><div class="hero-index" aria-hidden="true"><strong>01</strong><i></i><span>02</span><span>03</span></div>
<div class="hero-copy">{eyebrow("INNOVATION • TECHNOLOGY • RESULTS")}
<h1>BUILDING<br>YOUR DIGITAL<br><em>FUTURE.</em></h1>
<p class="hero-description">{BRAND} is a software house in {cfg["country"]} building custom software, websites, mobile apps and ERP systems.<br>Smart technology. Powerful ideas. Real business growth.</p>
<div class="hero-buttons"><a class="btn btn-primary" href="/services/">Explore Services <span aria-hidden="true">↗</span></a><a class="text-link" href="/about/">Discover Mairaj Tech <span aria-hidden="true">→</span></a></div>
<div class="hero-stats"><div><b>01</b><span>One trusted<br>technology partner</span></div><div><b>360°</b><span>Digital solutions<br>under one roof</span></div><div><b>∞</b><span>Possibilities<br>to build better</span></div></div></div>
<div class="hero-visual"><div class="orbit orbit-a"></div><div class="orbit orbit-b"></div><div class="visual-label label-top"><span class="pulse"></span> IDEAS INTO IMPACT</div>
<div class="logo-stage"><div class="logo-halo"></div>{hero_img}</div>
<div class="visual-label label-bottom">SOFTWARE <i>•</i> WEB <i>•</i> MOBILE <i>•</i> ERP</div></div>
<a class="scroll-cue" href="#services"><span></span> SCROLL TO EXPLORE</a></section>
<div class="ticker" aria-hidden="true"><div class="ticker-track">{ticker}</div></div>
<section class="section section-wrap" id="services" aria-labelledby="services-heading"><div class="section-heading"><div>{eyebrow("WHAT WE DO").replace('<p class="eyebrow">', '<p class="eyebrow">')}<h2 id="services-heading">Technology that<br><em>works for you.</em></h2></div><p class="section-intro">From your first idea to a complete digital ecosystem, we create practical solutions designed around the way your business works.</p></div>
<div class="service-grid">{home_services}</div></section>
<section class="about-section" id="about"><div class="section-wrap about-layout"><div class="about-art" aria-hidden="true"><div class="about-ring"></div><div class="about-monogram">MT<span>.</span></div><div class="about-caption">THINK SMARTER.<br>BUILD BETTER.</div></div>
<div class="about-copy">{eyebrow("ABOUT MAIRAJ TECH")}<h2>We make technology<br><em>make sense.</em></h2><p class="body-copy">Mairaj Tech is a software house focused on building useful, dependable and modern digital products. We bring design, development and business understanding together to solve everyday challenges with technology.</p><p class="body-copy">Whether you are starting from scratch or improving an existing system, we help turn complex requirements into clear, workable solutions.</p><a class="btn btn-outline" href="/about/">About {BRAND} <span aria-hidden="true">→</span></a></div></div></section>
<section class="section section-wrap" id="work" aria-labelledby="work-heading"><div class="section-heading"><div>{eyebrow("OUR WORK")}<h2 id="work-heading">Made around<br><em>your business.</em></h2></div><p class="section-intro">Every business is different. We shape each project around its users, processes and ambitions.</p></div>{featured_project()}</section>
<section class="industries-section section-wrap" id="industries" aria-labelledby="industries-heading"><div class="section-heading"><div>{eyebrow("INDUSTRIES WE SUPPORT")}<h2 id="industries-heading">Technology built<br><em>for your industry.</em></h2></div><p class="section-intro">We develop practical digital systems for businesses that need better control over operations, people, assets and information. <a class="link-arrow" href="/industries/">See industries →</a></p></div><div class="industry-grid">{home_ind}</div></section>
<section class="process-section" id="process" aria-labelledby="process-heading"><div class="section-wrap"><div class="section-heading"><div>{eyebrow("HOW WE WORK")}<h2 id="process-heading">From concept<br><em>to creation.</em></h2></div><p class="section-intro">A clear process keeps your project focused, transparent and moving in the right direction.</p></div><div class="process-grid">{home_proc}</div></div></section>
<div class="section-wrap home-faq">{faq_html(C.HOME_FAQS, "Questions we are often asked")}</div>
{cta_panel().replace('<section class="contact-section"', '<section class="contact-section section-wrap"')}
</main>'''
home_body = home_body.replace('<section class="contact-section" aria-labelledby="cta-h">', '<section class="contact-section section-wrap" id="contact" aria-labelledby="cta-h">')
page("/", "Mairaj Tech | Software, Web, Mobile App & ERP Development",
     "Mairaj Tech is a software house in Pakistan building custom software, websites, mobile apps and ERP systems for manufacturing, apparel and growing businesses.",
     home_body, crumbs=[("Home", "/")],
     extra=[{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in C.HOME_FAQS]}],
     preload='<link rel="preload" as="image" href="/assets/img/mairaj-tech-logo-768.webp" imagesrcset="/assets/img/mairaj-tech-logo-515.webp 515w, /assets/img/mairaj-tech-logo-768.webp 768w" imagesizes="(max-width:760px) 92vw, 515px" fetchpriority="high">')

# ---- Services hub
svc_cards = "".join(f'''<article class="service-card"><div class="service-top"><span class="service-number">{s["num"]} / 04</span><span class="service-icon" aria-hidden="true">{s["icon"]}</span></div><h3>{s["name"]}</h3><p>{s["short"]}</p><a href="/services/{s["slug"]}/">{s["cta"]} <span aria-hidden="true">↗</span></a></article>''' for s in C.SERVICES)
hub_blocks = f'''<section class="content-block"><h2>Four services, <em>one team.</em></h2><div class="card-grid">{svc_cards}</div></section>
<section class="content-block"><h2>How we work</h2><div class="process-grid">{home_proc}</div></section>
<section class="content-block"><h2>See it in practice</h2><div class="prose"><p>Our featured project, a <a class="link-arrow" href="/portfolio/machine-management-erp/">Machine Management ERP</a>, shows how we combine software, dashboards and industry understanding in one system. You can also browse the <a class="link-arrow" href="/industries/">industries we support</a>.</p></div></section>
{author_box()}{cta_panel()}'''
page("/services/", "Software, Web, Mobile & ERP Services | Mairaj Tech",
     "Explore Mairaj Tech services: custom software development, website development, mobile applications and ERP solutions for businesses in Pakistan.",
     inner([("Home", "/"), ("Services", "/services/")], "OUR SERVICES", "Software, web, mobile and ERP <em>services.</em>",
           "From your first idea to a complete digital ecosystem, Mairaj Tech creates practical solutions designed around the way your business works.",
           f'<a class="btn btn-primary" href="{wa("Hello Mairaj Tech, I would like to discuss your services.")}" target="_blank" rel="noopener noreferrer">Talk to us <span aria-hidden="true">↗</span></a>', hub_blocks),
     crumbs=[("Home", "/"), ("Services", "/services/")], ptype="CollectionPage")

# ---- Service pages
for s in C.SERVICES:
    path = f"/services/{s['slug']}/"
    intro = "".join(f"<p>{p}</p>" for p in s["intro"])
    builds = "".join(f"<li>{b}</li>" for b in s["builds"])
    cards = "".join(f'<div class="info-card"><h3>{h}</h3><p>{p}</p></div>' for h, p in s["cards"])
    rel = {x["slug"]: x for x in C.SERVICES}
    related = "".join(f'<a href="/services/{r}/">{rel[r]["name"]}</a>' for r in s["related"]) + '<a href="/industries/">Industries we support</a>' + '<a href="/portfolio/machine-management-erp/">Machine Management ERP case study</a>'
    blocks = f'''<section class="content-block"><h2>How we approach <em>{lc(s["name"])}</em></h2><div class="prose">{intro}</div></section>
<section class="content-block"><h2>What we can build</h2><ul class="check-list">{builds}</ul></section>
<section class="content-block"><h2>Why work with {BRAND}</h2><div class="card-grid">{cards}</div></section>
<section class="content-block"><h2>Our process</h2><div class="process-grid">{home_proc}</div></section>
{faq_html(s["faqs"])}
<section class="content-block"><h2>Related pages</h2><div class="related">{related}</div></section>
{author_box()}{cta_panel(msg=f"Hello Mairaj Tech, I am interested in {s['name']}.")}'''
    crumbs = [("Home", "/"), ("Services", "/services/"), (s["name"], path)]
    page(path, s["title"], s["desc"],
         inner(crumbs, "SERVICE", s["h1"], s["lead"],
               f'<a class="btn btn-primary" href="{wa("Hello Mairaj Tech, I am interested in " + s["name"] + ".")}" target="_blank" rel="noopener noreferrer">{s["cta"]} <span aria-hidden="true">↗</span></a><a class="text-link" href="/contact/">Contact page <span aria-hidden="true">→</span></a>', blocks),
         crumbs=crumbs,
         extra=[{"@type": "Service", "@id": url(path) + "#service", "name": s["name"], "serviceType": s["name"], "description": s["desc"], "url": url(path),
                 "provider": {"@id": url("/#organization")}, "areaServed": {"@type": "Country", "name": cfg["country"]}},
                {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faqs"]]}])

# ---- Portfolio hub + case study
tiles = f'''<div class="work-grid"><div class="work-tile work-large"><div class="tile-art dashboard-art" aria-hidden="true"><div class="dash-side"></div><div class="dash-main"><i></i><i></i><i></i><b></b></div></div><div class="tile-caption"><span>BUSINESS SYSTEMS</span><h3><a href="/services/software-development/">Custom dashboards &amp; management systems</a></h3></div></div>
<div class="work-tile"><div class="tile-art web-art" aria-hidden="true"><div class="browser"><i></i><i></i><i></i><b></b><span></span></div></div><div class="tile-caption"><span>DIGITAL PRESENCE</span><h3><a href="/services/web-development/">Modern websites &amp; e-commerce</a></h3></div></div>
<div class="work-tile"><div class="tile-art app-art" aria-hidden="true"><div class="phone"><i></i><b></b><span></span><span></span></div></div><div class="tile-caption"><span>CONNECTED EXPERIENCES</span><h3><a href="/services/mobile-app-development/">Mobile apps &amp; digital tools</a></h3></div></div></div>'''
port_blocks = f'''<section class="content-block"><h2>Featured project</h2>{featured_project()}</section>
<section class="content-block"><h2>What else we can build</h2><div class="prose"><p>Every business is different. Beyond ERP, we shape software, websites and mobile apps around each client's users, processes and ambitions.</p></div><br>{tiles}</section>
{cta_panel()}'''
page("/portfolio/", "Portfolio: Machine Management ERP | Mairaj Tech",
     "See Mairaj Tech's featured project, a Machine Management ERP for apparel and manufacturing, and the kinds of software, web and mobile solutions we build.",
     inner([("Home", "/"), ("Portfolio", "/portfolio/")], "OUR WORK", "Made around <em>your business.</em>",
           "A look at the systems we build, starting with our Machine Management ERP for industrial and apparel operations.", "", port_blocks),
     crumbs=[("Home", "/"), ("Portfolio", "/portfolio/")], ptype="CollectionPage")

cs_path = "/portfolio/machine-management-erp/"
mods = "".join(f"<li>{m}</li>" for m in C.ERP_MODULES)
shots = f'''<div class="shot-grid single"><figure>{pic("machine-erp-dashboard-1", [640, 1280], "Machine Management ERP dashboard showing machine status, spare parts inventory, maintenance and QA metrics", "(max-width:1000px) 92vw, 1000px", lazy=False, prio=True)}<figcaption>The main dashboard brings machine status, spare parts inventory, maintenance and QA metrics together in one view.</figcaption></figure></div><br>
<div class="shot-grid"><figure>{pic("machine-erp-dashboard-2", [640, 1280], "Machine Management ERP quality assurance charts and inventory reports", "(max-width:600px) 92vw, 480px")}<figcaption>Quality assurance charts and inventory reports.</figcaption></figure>
<figure>{pic("machine-erp-dashboard-3", [640, 1280], "Machine Management ERP stock, preventive maintenance and QA tables", "(max-width:600px) 92vw, 480px")}<figcaption>Stock, preventive maintenance and QA tables.</figcaption></figure></div>'''
cs_blocks = f'''<section class="content-block">{shots}</section>
<section class="content-block"><h2>The <em>challenge</em></h2><div class="prose"><p>In sewing and apparel factories, machines are the production line. When machine records, spare parts and maintenance schedules sit in separate files or on paper, breakdowns take longer to fix and it is hard to see what is overdue, what is in stock and where quality problems begin.</p></div></section>
<section class="content-block"><h2>The <em>solution</em></h2><div class="prose"><p>The Machine Management ERP is a centralized system that helps factories manage sewing machine assets, spare parts, preventive maintenance, breakdowns and quality assurance from one dashboard. Each team works in the module it needs, and managers get a single view of the operation.</p></div></section>
<section class="content-block"><h2>What the system covers</h2><ul class="check-list">{mods}</ul></section>
<section class="content-block"><h2>Who it is for</h2><div class="prose"><p>The system is designed for apparel and garment manufacturers and for other industrial operations that depend on machines, including leather and gloves, sportswear and textiles. See all <a class="link-arrow" href="/industries/">industries we support</a>.</p><p>Looking for something similar? Our <a class="link-arrow" href="/services/erp-solutions/">ERP solutions</a> and <a class="link-arrow" href="/services/software-development/">custom software development</a> services can be shaped around your own workflow.</p></div></section>
{author_box()}{cta_panel("Need a similar<br><em>system?</em>", "Tell us about your machines, parts and maintenance process and we will suggest how an ERP could help.", "Hello Mairaj Tech, I am interested in a Machine Management ERP for my factory.")}'''
page(cs_path, "Machine Management ERP for Apparel Factories | Mairaj Tech",
     "Case study: a Machine Management ERP for sewing machine, apparel and manufacturing operations covering assets, spare parts, maintenance, breakdowns and QA.",
     inner([("Home", "/"), ("Portfolio", "/portfolio/"), ("Machine Management ERP", cs_path)], "CASE STUDY · INDUSTRIAL ERP", "Machine Management ERP <em>for apparel and manufacturing.</em>",
           "Sewing Machine Management System for Apparel &amp; Manufacturing Operations: machine assets, spare parts, preventive maintenance, breakdowns and quality assurance from one dashboard.",
           f'<a class="btn btn-primary" href="{wa("Hello Mairaj Tech, I am interested in a Machine Management ERP for my factory.")}" target="_blank" rel="noopener noreferrer">Request a Similar ERP <span aria-hidden="true">↗</span></a>', cs_blocks),
     crumbs=[("Home", "/"), ("Portfolio", "/portfolio/"), ("Machine Management ERP", cs_path)], og_type="article",
     extra=[{"@type": "Article", "@id": url(cs_path) + "#article", "headline": "Machine Management ERP for Apparel and Manufacturing Operations", "description": "Case study of a Machine Management ERP covering machine assets, spare parts, maintenance, breakdowns and quality assurance.",
             "image": url("/assets/img/machine-erp-dashboard-1-1280.webp"), "datePublished": cfg["published"], "dateModified": TODAY, "mainEntityOfPage": url(cs_path),
             "author": "__AUTHOR__", "publisher": {"@id": url("/#organization")}}])

# ---- Industries
ind_blocks = "".join(f'''<section class="content-block" id="{re.sub(r"[^a-z]+", "-", plain(n).lower()).strip("-")}"><h2>{n}</h2><div class="prose"><p>{long}</p><p>Related: <a class="link-arrow" href="/services/erp-solutions/">ERP solutions</a> · <a class="link-arrow" href="/portfolio/machine-management-erp/">Machine Management ERP</a></p></div></section>''' for n, short, long in C.INDUSTRIES)
page("/industries/", "Industries We Support: Apparel, Leather & More | Mairaj Tech",
     "Mairaj Tech builds software and ERP systems for apparel and garments, leather and gloves, sportswear and textiles, and industrial machinery businesses.",
     inner([("Home", "/"), ("Industries", "/industries/")], "INDUSTRIES WE SUPPORT", "Technology built <em>for your industry.</em>",
           "We develop practical digital systems for businesses that need better control over operations, people, assets and information.",
           f'<a class="btn btn-primary" href="{wa("Hello Mairaj Tech, I would like to discuss a solution for my industry.")}" target="_blank" rel="noopener noreferrer">Discuss your industry <span aria-hidden="true">↗</span></a>',
           ind_blocks + cta_panel()),
     crumbs=[("Home", "/"), ("Industries", "/industries/")], ptype="CollectionPage")

# ---- About
about_cards = "".join(f'<div class="info-card"><h3><a href="/services/{s["slug"]}/">{s["name"]}</a></h3><p>{s["short"]}</p></div>' for s in C.SERVICES)
about_blocks = f'''<section class="content-block"><h2>Who we are</h2><div class="prose"><p>Mairaj Tech is a software house focused on building useful, dependable and modern digital products. We bring design, development and business understanding together to solve everyday challenges with technology.</p><p>Whether you are starting from scratch or improving an existing system, we help turn complex requirements into clear, workable solutions.</p></div></section>
<section class="content-block"><h2>What we do</h2><div class="card-grid">{about_cards}</div></section>
<section class="content-block"><h2>How we work</h2><div class="process-grid">{home_proc}</div></section>
<section class="content-block"><h2>Where we focus</h2><div class="prose"><p>We build for businesses that need better control over operations, people, assets and information, with a focus on apparel and garments, leather and gloves, sportswear and textiles, and industrial machinery. See our <a class="link-arrow" href="/industries/">industries</a> and our <a class="link-arrow" href="/portfolio/machine-management-erp/">featured ERP project</a>.</p></div></section>
{author_box("About the author")}{cta_panel("Work with<br><em>Mairaj Tech.</em>", "Tell us about your business and what you would like to improve.", "Hello Mairaj Tech, I would like to work with you.")}'''
page("/about/", "About Mairaj Tech | Software House in Pakistan",
     "Mairaj Tech is a software house that brings design, development and business understanding together to build dependable software, web, mobile and ERP solutions.",
     inner([("Home", "/"), ("About", "/about/")], "ABOUT MAIRAJ TECH", "We make technology <em>make sense.</em>",
           "A software house focused on useful, dependable and modern digital products.", "", about_blocks),
     crumbs=[("Home", "/"), ("About", "/about/")], ptype="AboutPage")

# ---- Contact
opts = "".join(f"<option>{s['name']}</option>" for s in C.SERVICES) + "<option>Not sure yet</option>"
contact_blocks = f'''<section class="content-block"><div class="contact-grid">
<div><h2>Tell us about your <em>project</em></h2><form class="contact-form" id="lead-form" data-wa="{cfg["whatsapp_number"]}">
<label>Your name<input name="name" type="text" autocomplete="name" required></label>
<label>What do you need?<select name="service">{opts}</select></label>
<label>Project details<textarea name="message" required placeholder="A few lines about your business and what you would like to build"></textarea></label>
<button class="btn btn-primary" type="submit">Send on WhatsApp <span aria-hidden="true">↗</span></button>
<p style="font-size:12px;color:#8fa4c0;margin:0">This opens WhatsApp with your message ready to send.</p></form></div>
<div class="contact-details"><h2>Reach us directly</h2>
<a class="detail" href="tel:{cfg["phone_e164"]}"><small>CALL</small><b>{cfg["phone_display"]}</b></a>
<a class="detail" href="{wa("Hello Mairaj Tech, I have a project inquiry.")}" target="_blank" rel="noopener noreferrer"><small>WHATSAPP</small><b>Message us on WhatsApp</b></a>
</div></div></section>
<section class="content-block"><h2>Explore first</h2><div class="related"><a href="/services/">Services</a><a href="/portfolio/machine-management-erp/">Machine Management ERP</a><a href="/industries/">Industries</a><a href="/about/">About us</a></div></section>'''
page("/contact/", "Contact Mairaj Tech | Call or WhatsApp",
     "Contact Mairaj Tech to discuss custom software, a website, a mobile app or an ERP system. Call 0321-6161861 or message us on WhatsApp.",
     inner([("Home", "/"), ("Contact", "/contact/")], "CONTACT", "Let's build <em>something great.</em>",
           "Tell us what you are planning and we will explore how the right technology can help.", "", contact_blocks),
     crumbs=[("Home", "/"), ("Contact", "/contact/")], ptype="ContactPage")

# ---- 404
page("/404.html", "Page not found | Mairaj Tech",
     "This page could not be found. Visit the Mairaj Tech home page or browse our software, web, mobile and ERP services.",
     f'''<main id="main"><div class="section-wrap"><header class="page-hero" style="padding-top:70px">{eyebrow("ERROR 404")}<h1>Page <em>not found.</em></h1><p class="lead">The page you are looking for may have moved. Try one of these instead.</p>
<div class="related"><a href="/">Home</a><a href="/services/">Services</a><a href="/portfolio/">Portfolio</a><a href="/industries/">Industries</a><a href="/about/">About</a><a href="/contact/">Contact</a></div></header></div></main>''',
     canonical=False, in_sitemap=False)

# ------------------------------------------------------------------ render
def schema_graph(p):
    a = cfg["author"]
    org = {"@type": "Organization", "@id": url("/#organization"), "name": BRAND, "legalName": cfg["legal_name"], "url": url("/"),
           "logo": {"@type": "ImageObject", "url": url("/assets/img/apple-touch-icon.png"), "width": 180, "height": 180},
           "image": url("/assets/img/og-image.png"), "telephone": cfg["phone_e164"], "areaServed": {"@type": "Country", "name": cfg["country"]},
           "description": "Software house building custom software, websites, mobile applications and ERP systems.",
           "contactPoint": [{"@type": "ContactPoint", "telephone": cfg["phone_e164"], "contactType": "sales", "availableLanguage": ["English", "Urdu"]}]}
    if SOCIALS: org["sameAs"] = list(SOCIALS.values())
    site = {"@type": "WebSite", "@id": url("/#website"), "url": url("/"), "name": BRAND, "inLanguage": "en", "publisher": {"@id": url("/#organization")}}
    pu = url(p["path"])
    web = {"@type": p["ptype"], "@id": pu + "#webpage", "url": pu, "name": p["title"], "description": p["desc"], "inLanguage": "en", "isPartOf": {"@id": url("/#website")}, "dateModified": TODAY,
           "primaryImageOfPage": {"@type": "ImageObject", "url": url("/assets/img/og-image.png")}}
    graph = [org, site, web]
    if len(p["crumbs"]) > 1:
        web["breadcrumb"] = {"@id": pu + "#breadcrumb"}
        graph.append({"@type": "BreadcrumbList", "@id": pu + "#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": plain(n), "item": url(pp)} for i, (n, pp) in enumerate(p["crumbs"])]})
    if a["type"] == "Person":
        auth = {"@type": "Person", "@id": url("/#author"), "name": a["name"], "jobTitle": a["job_title"], "description": a["bio"], "worksFor": {"@id": url("/#organization")}}
        if a.get("url"): auth["url"] = a["url"]
        if a.get("same_as"): auth["sameAs"] = a["same_as"]
        graph.append(auth); aref = {"@id": url("/#author")}
    else:
        aref = {"@id": url("/#organization")}
    for e in p["extra"]:
        e = json.loads(json.dumps(e).replace('"__AUTHOR__"', json.dumps(aref)))
        graph.append(e)
    return {"@context": "https://schema.org", "@graph": graph}

def render(p):
    pu = url(p["path"]); t = esc(p["title"]); d = esc(p["desc"])
    og_img = url("/assets/img/og-image.png")
    ver = "".join([f'<meta name="google-site-verification" content="{esc(cfg["google_site_verification"])}">' if cfg["google_site_verification"] else "",
                   f'<meta name="msvalidate.01" content="{esc(cfg["bing_site_verification"])}">' if cfg["bing_site_verification"] else ""])
    canon = f'<link rel="canonical" href="{pu}">' if p["canonical"] else ""
    ld = json.dumps(schema_graph(p), ensure_ascii=False, separators=(",", ":"))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
{canon}
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="theme-color" content="#07152f">
{ver}
<meta property="og:type" content="{p["og_type"]}"><meta property="og:site_name" content="{BRAND}"><meta property="og:locale" content="en_US">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{pu}">
<meta property="og:image" content="{og_img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{BRAND} Software House logo">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{og_img}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png"><link rel="icon" type="image/png" sizes="192x192" href="/assets/img/favicon-192.png"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
{p["preload"] or ""}
<link rel="stylesheet" href="{CSS_URL}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<script>try{{localStorage.getItem('mt-theme')==='light'&&document.body.classList.add('light')}}catch(e){{}}</script>
<div class="page-glow glow-one" aria-hidden="true"></div><div class="page-glow glow-two" aria-hidden="true"></div>
{header(p["path"])}
{p["body"]}
{footer()}
<script src="{JS_URL}" defer></script>
</body>
</html>
'''

for p in PAGES:
    out = f"{DIST}{p['path']}" if p["path"].endswith(".html") else f"{DIST}{p['path']}index.html"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(render(p))

# ------------------------------------------------------------------ crawl files
sm = "".join(f"  <url>\n    <loc>{url(p['path'])}</loc>\n    <lastmod>{TODAY}</lastmod>\n  </url>\n" for p in PAGES if p["sitemap"])
open(f"{DIST}/sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')

BOTS = ["Googlebot", "Googlebot-Image", "Bingbot", "Applebot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "anthropic-ai",
        "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Meta-ExternalAgent", "cohere-ai", "DuckDuckBot"]
robots = "# Search engines and AI assistants are welcome to crawl and cite this site.\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in BOTS) + f"User-agent: *\nAllow: /\n\nSitemap: {url('/sitemap.xml')}\n"
open(f"{DIST}/robots.txt", "w").write(robots)

llms = f"# {BRAND}\n\n> {BRAND} is a software house in {cfg['country']} that designs and builds custom software, websites, mobile applications and ERP systems, with a focus on apparel, garment, leather, textile and industrial machinery businesses.\n\n## Services\n" + "".join(f"- [{s['name']}]({url('/services/' + s['slug'] + '/')}): {s['short']}\n" for s in C.SERVICES) + f"\n## Company\n- [About {BRAND}]({url('/about/')}): Who we are and how we work\n- [Machine Management ERP case study]({url('/portfolio/machine-management-erp/')}): ERP for sewing machine, apparel and manufacturing operations\n- [Industries we support]({url('/industries/')}): Apparel and garments, leather and gloves, sportswear and textiles, industrial machinery\n- [Contact]({url('/contact/')}): Phone {cfg['phone_display']} and WhatsApp\n"
open(f"{DIST}/llms.txt", "w").write(llms)

hs = f'''# Apache (cPanel / most shared hosting). Single-hop redirects: every variant goes straight to https://{HOST}/ in ONE step.
Options -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html
<IfModule mod_rewrite.c>
RewriteEngine On
# 1) /index.html (and /folder/index.html) -> clean URL
RewriteCond %{{THE_REQUEST}} \\s/+(.*?)index\\.html[\\s?] [NC]
RewriteRule ^ https://{HOST}/%1 [R=301,L,NE]
# 2) folder without trailing slash -> with slash (canonical host + https in the same hop)
RewriteCond %{{REQUEST_FILENAME}} -d
RewriteCond %{{REQUEST_URI}} !/$
RewriteRule ^(.*)$ https://{HOST}/$1/ [R=301,L]
# 3) http or wrong host (www / non-www) -> https canonical host
RewriteCond %{{HTTPS}} off [OR]
RewriteCond %{{HTTP_HOST}} !^{re.escape(HOST)}$ [NC]
RewriteRule ^ https://{HOST}%{{REQUEST_URI}} [R=301,L,NE]
</IfModule>
<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript application/json application/ld+json image/svg+xml text/plain application/xml
</IfModule>
<IfModule mod_headers.c>
Header set X-Content-Type-Options "nosniff"
Header set Referrer-Policy "strict-origin-when-cross-origin"
<FilesMatch "\\.(css|js|woff2)$">
Header set Cache-Control "public, max-age=31536000, immutable"
</FilesMatch>
<FilesMatch "\\.(webp|png|ico)$">
Header set Cache-Control "public, max-age=2592000"
</FilesMatch>
<FilesMatch "\\.(html|xml|txt)$">
Header set Cache-Control "public, max-age=0, must-revalidate"
</FilesMatch>
</IfModule>
AddType font/woff2 .woff2
AddType image/webp .webp
'''
open(f"{DIST}/.htaccess", "w").write(hs)
open(f"{DIST}/_redirects", "w").write("# Netlify / Cloudflare Pages\n/index.html  /  301\n/*/index.html  /:splat/  301\n")
open(f"{DIST}/_headers", "w").write("/assets/css/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/js/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/img/*\n  Cache-Control: public, max-age=2592000\n")
print(f"Built {len(PAGES)} pages -> {DIST}  (site url: {SITE})")
