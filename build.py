# -*- coding: utf-8 -*-
"""Generate the static site for Zining Liu's portfolio.

All content lives in ENTRIES below. Run `python3 build.py` to rewrite the
eight HTML files; assets/css/site.css and assets/js/site.js are never touched.
"""
import os, html
from PIL import Image

SITE = os.path.dirname(os.path.abspath(__file__))
NAME = "Zining Liu"
ASSET_V = "7"   # bump when an image is replaced, to bypass browser caches

NAV = [
    ("liweaving.html",    "01 LiWeaving"),
    ("soundscape.html",   "02 Soundscape"),
    ("bodymr.html",       "03 Mixed Reality"),
    ("latent-agent.html", "04 Latent Agent"),
    ("index.html#other",  "Other Works"),
    ("index.html#about",  "About"),
]

RESEARCH = [
    dict(
        slug="bodymr.html", num="01", kind="Research Project",
        title="Humanizing Mixed Reality",
        sub="Interactive design with behavioral computation",
        card="bodymr.jpg",
        card_alt="Wireframe drawing of generated shell roof forms built from dense coloured lines",
        meta=[("Location", "Tianjin, China"),
              ("Date", "Jun. – Jul. 2025"),
              ("My role", "50% Group conceptual design<br>70% Module development<br>50% User study"),
              ("Group member", "Zining Liu, Yiying Wang, Leding Hu, Lu Xu, Yifan Xu")],
        year="2025", note="Tracked with ZED depth cameras (34 skeletal keypoints per person) and visualised on a Quest 3 headset.",
        tags="Behavioral computation, pix2pix GAN, mixed reality, depth sensing",
        abstract=[
            "BodyMR is an embodied interaction system that translates real-time social behaviors into spatial form. Using ZED depth cameras, the system tracks participants’ movements and extracts 34 three-dimensional skeletal keypoints per individual. Socially intensified interactions are computed and accumulated into dynamic social heatmaps, revealing latent socio-behavioral structures within small-scale environments.",
            "A paired dataset of heatmaps and roof geometries is then used to train a conditional pix2pix GAN, enabling the generation of architectural roof forms driven by social interaction patterns. These forms are visualised in real time through an XR environment using a Quest 3 headset, allowing users to perceive how their everyday social relationships are algorithmically embedded into spatial configurations.",
        ],
        plates=[
            (18, "Overview",               "Project statement"),
            (19, "Behavioral Computation", "Five indices — distance proximity, velocity coherence, gaze relation, attitude engagement and micro-action evaluation — weighted into a single social-intensity field"),
            (20, "Heatmaps to Form",       "Dataset of 40 roof forms paired with accumulated social heatmaps, and the pix2pix training progression"),
            (21, "XR Visualization",       "The generated roof geometry perceived in situ through a Quest 3 headset"),
        ],
    ),
    dict(
        slug="soundscape.html", num="02", kind="Research Project",
        title="Urban Soundscape",
        sub="A two-stage framework for urban sound composition and perceptual prediction",
        card="soundscape.jpg",
        card_alt="Line drawing of a city as contour islands, each marked with a sound icon — birdsong, music, traffic, wind, footsteps",
        meta=[("Date", "Aug. – Nov. 2025")],
        year="2025", note="Built on 40,000 street-view samples, 2,000 crowd-sourced audio recordings and 200 perception ratings.",
        tags="Machine learning, geospatial data, sound source separation, XGBoost, CNN14",
        abstract=[
            "Sound, as a pervasive yet often underrepresented dimension of urban environments, plays a crucial role in shaping everyday experience, environmental comfort and well-being. This project investigates the relationship between urban form, sound composition and human perception, using data-driven methods to make urban soundscapes measurable, predictable and designable. The study begins with large-scale data collection, integrating street-view imagery, environmental audio recordings and structured geospatial information to capture both the physical and acoustic characteristics of urban spaces.",
            "Building on this dataset, pre-trained sound source separation and semantic segmentation models are used to decompose audio recordings and extract visual features from street-view images. These features are then combined with land-use and POI data to train machine learning models that predict urban sound source composition. In a second stage, synthesised sound scenes are used to train CNN-based models to predict multidimensional soundscape perception. By linking urban features to both sound composition and perceptual outcomes, this framework supports sound-based urban exploration for the public and provides designers with a predictive tool to inform sound-aware urban design decisions.",
        ],
        plates=[
            (11, "Overview",                 "Project statement"),
            (12, "Introduction & Framework", "Why sound matters in urban research, the six urban sound sources, and the two-stage data-to-perception framework"),
            (13, "Sound Mixtures",           "Synthesised sound scenes composed from the six sources"),
            (14, "Land Use & POI",           "Sample sites described by land-use composition and POI density"),
            (15, "Prediction / Composition", "City-wide prediction of sound source composition via an XGBoost ensemble"),
            (16, "Prediction / Perception",  "CNN prediction of multidimensional soundscape perception — eventful, calm, pleasant, chaotic"),
            (17, "Feature Attribution",      "Street-view segmentation ratios paired with the predicted sound composition"),
        ],
    ),
    dict(
        slug="liweaving.html", num="03", kind="Research Project",
        title="LiWeaving",
        sub="Generative AI for Li brocade design supporting cultural interpretability and creative expression",
        card="liweaving.jpg",
        card_alt="Detail of a hand-woven Hainan Li brocade textile in indigo, ochre and cream",
        meta=[("Timeline", "Jun. – Aug. 2025"),
              ("My role", "50% Group conceptual design<br>80% Data analysis<br>70% Model training<br>50% User study"),
              ("Group member", "Zining Liu, Yunfan Zhao"),
              ("Video", '<a href="https://youtu.be/YdIIAA9SFBw" target="_blank" rel="noopener">youtu.be/YdIIAA9SFBw</a>')],
        year="2025", note='Full project video at <a href="https://youtu.be/YdIIAA9SFBw" target="_blank" rel="noopener">youtu.be/YdIIAA9SFBw</a>.',
        tags="Generative AI, cultural heritage, diffusion models, CLIP annotation, user study",
        abstract=[
            "Li brocade weaving, a national intangible cultural heritage of China, embodies cultural symbolism through motifs that express rituals, beliefs, and daily life. Yet its transmission and innovation face challenges: databases lack systematic semantic annotation, AI design emphasises aesthetics over meaning, and production still depends on inheritors’ manual experience.",
            "We present LiWeaving, a generative AI-driven system designed to support Li brocade inheritors and learners in creating culturally meaningful motifs, and further enabling Li brocade design in contemporary contexts.",
            "Our findings demonstrate that LiWeaving balances cultural interpretability and creative expression: by scaffolding cultural semantics, the system allowed novices to engage with the craft’s symbolic layer, not just its surface aesthetics — where AI does not simply generate outputs, but supports users in reasoning about cultural constraints, symbolism and variation during the creative process.",
        ],
        plates=[
            (3,  "Overview",           "Project statement and Li brocade reference"),
            (4,  "Field Study",        "Comprehensive study of Hainan Li brocade — motif taxonomy, weaving methods, tools, fibres, costumes and plant dyes — and the semantic mapping of motifs"),
            (5,  "Research Framework", "A. Dataset · B. Model (forward and reverse diffusion) · C. User interaction"),
            (6,  "System / A1–A3",     "LiGeneration, CLIP retrieval with similarity scoring, and LiQwen motif explanation"),
            (7,  "System / A4–A7",     "Colour editing, digital collage, weaving simulation and situated cultural application"),
            (8,  "Expert Evaluation",  "N = 4, scored across structure, creativity, aesthetic, cultural and semantic dimensions"),
            (9,  "User Study",         "N = 20, baseline versus LiWeaving comparison and evaluation"),
            (10, "Participants",       "Participant profiles and discussion of the findings"),
        ],
    ),
    dict(
        slug="latent-agent.html", num="04", kind="Research Project",
        title="Latent Agent",
        sub="Co-designing with robotic arms of different preferences",
        card="latentagent.jpg",
        card_alt="A small green robotic arm beside a laptop showing a block model, with red, blue and yellow blocks on the table",
        meta=[("Timeline", "Sep. – Dec. 2025")],
        year="2025", note="Four participants, three robot preferences, three rounds each.",
        tags="Human–robot interaction, shape grammar, co-design, behavioral preference",
        abstract=[
            "This project investigates human–robot co-design by examining how different robotic behavioral preferences influence human design decisions and perceptions of collaboration within a shared design task.",
            "In a 3×3×3 block-building game, a human and a robotic arm take turns placing coloured blocks to jointly generate a structure. The robotic arm participates with distinct behavioral preferences. These preferences are not explicitly revealed, but gradually emerge through its placement actions and the resulting forms. An embedded shape grammar links block colours to visible faces, allowing the structure to continuously evolve through interaction.",
            "By comparing interaction processes under different robotic preferences, the project focuses on how humans adapt their design strategies during co-design, and how their perceptions of collaboration, trust and design agency are formed over time.",
        ],
        plates=[
            (22, "Overview",      "Project statement"),
            (23, "Preferences",   "Robot A consistency-driven, Robot B symmetry-oriented, Robot C diversity-maximising"),
            (24, "Shape Grammar", "Basic units, structural prototypes and the connection rule linking block colour to visible faces"),
            (25, "User Study",    "Design results, shape-grammar outcomes and inferred preference across three rounds and four participants"),
            (26, "Setup",         "Human–robot turn-taking in the 3×3×3 block-building game"),
        ],
    ),
]

WORKS = []

ENTRIES = RESEARCH + WORKS


def e(s):
    return html.escape(s, quote=True)


NAV_ITEMS = [("index.html#works", "Works"), ("mailto:ziningl@mit.edu", "Contact")]


def head(title, desc):
    nav = "\n".join('        <a href="%s">%s</a>' % (h, e(t)) for h, t in NAV_ITEMS)
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:type" content="website">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/InterTight-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
</head>
<body>

<header class="topbar">
  <div class="wrap">
    <a class="brand" href="index.html">Zining Liu</a>
    <nav class="nav" aria-label="Primary">
%s
    </nav>
  </div>
</header>
""" % (e(title), e(desc), e(title), e(desc), nav)


FOOT = """
<footer class="foot">
  <div class="wrap">
    <div class="foot__cols">
      <div>
        <span>&copy; Zining Liu 2021&ndash;2026.</span>
        <span>All rights reserved.</span>
      </div>
      <div>
        <a href="mailto:ziningl@mit.edu">ziningl@mit.edu</a>
      </div>
      <div>
        <a href="index.html#works">Works</a>
        <a href="mailto:ziningl@mit.edu">Contact</a>
      </div>
      <div>
        <span>SMArchS Computation, MIT</span>
      </div>
    </div>
  </div>
</footer>

<script src="assets/js/site.js"></script>
</body>
</html>
"""


def plate(pg, label, caption, text=None):
    key = "p%02d" % pg if isinstance(pg, int) else pg
    src = "assets/pages/%s.jpg?v=%s" % (key, ASSET_V)
    thumb = "assets/thumbs/%s.jpg?v=%s" % (key, ASSET_V)
    with Image.open(os.path.join(SITE, "assets/pages/%s.jpg" % key)) as im:
        w, h = im.size
    lead = ('        <p class="plate__text">%s</p>\n' % e(text)) if text else ""
    return """      <figure class="plate">
%s        <button type="button" data-full="%s" data-caption="%s">
          <img src="%s" srcset="%s 760w, %s %dw" sizes="(max-width: 900px) 92vw, 1160px"
               alt="%s" loading="lazy" width="%d" height="%d">
        </button>
        <figcaption><b>%s</b> &mdash; %s</figcaption>
      </figure>""" % (lead, src, e(caption), thumb, thumb, src, w, e(caption), w, h, e(label), e(caption))


def pager(i):
    prev = ENTRIES[i - 1] if i > 0 else None
    nxt = ENTRIES[i + 1] if i < len(ENTRIES) - 1 else None
    left = ('<a href="%s">Previous<strong>%s</strong></a>' % (prev["slug"], e(prev["title"]))
            if prev else '<a href="index.html">Index<strong>All work</strong></a>')
    right = ('<a class="r" href="%s">Next<strong>%s</strong></a>' % (nxt["slug"], e(nxt["title"]))
             if nxt else '<a class="r" href="index.html">Index<strong>All work</strong></a>')
    return '<nav class="wrap pager" aria-label="Project navigation">\n  %s\n  %s\n</nav>' % (left, right)


def card(p):
    venue = ('\n      <p class="card__venue">%s</p>' % e(p["venue"])) if p.get("venue") else ""
    return """    <a class="card" href="%s">
      <div class="card__fig"><img src="assets/cards/%s?v=%s" alt="%s" loading="lazy" width="1200" height="1200"></div>
      <h3>%s</h3>
      <p class="card__sub">%s</p>%s
    </a>""" % (p["slug"], p["card"], ASSET_V, e(p["card_alt"]), e(p["title"]), e(p["sub"]), venue)


# ------------------------------------------------------------- entry pages
for i, p in enumerate(ENTRIES):
    rest = p["plates"]
    doc = [head("%s — %s" % (p["title"], NAME), p["sub"])]
    doc.append('<main>\n\n<section class="wrap titleblock">')
    doc.append("  <div>\n    <h1>%s</h1>\n    <p class=\"sub\">%s</p>\n  </div>"
               % (e(p["title"]), e(p["sub"])))
    half = (len(p["meta"]) + 1) // 2
    for group in (p["meta"][:half], p["meta"][half:]):
        rows = "".join("      <dt>%s</dt><dd>%s</dd>\n" % (e(k), v) for k, v in group)
        doc.append("  <dl>\n%s  </dl>" % rows)
    doc.append("</section>\n")

    if p["note"]:
        doc.append('<section class="wrap"><p class="note"><b>Note:</b> %s</p></section>\n' % p["note"])
    else:
        doc.append('<section class="wrap"><p class="divider"></p></section>\n')

    doc.append('<section class="wrap body">')
    doc.append("  <h2>Abstract</h2>")
    doc.extend("  <p>%s</p>" % e(t) for t in p["abstract"])
    doc.append("</section>\n")

    if rest:
        doc.append('<section class="wrap plates">')
        doc.extend(plate(*pl) for pl in rest)
        doc.append("</section>\n")

    doc.append(pager(i))
    doc.append("\n</main>")
    doc.append(FOOT)
    open(os.path.join(SITE, p["slug"]), "w").write("\n".join(doc))

# ------------------------------------------------------------------- index
idx = [head("Zining Liu",
            "Selected works of 2021–2026 by Zining Liu — multimodal learning, vision–language models, agentic systems and computational design.")]
idx.append("""<main>

<section class="wrap intro">
  <h1>Zining Liu</h1>
  <p class="bio">I'm a SMArchS Computation student at MIT. My research focuses on artificial intelligence and computational design, with interests in multimodal learning, vision-language models, and agentic systems. I investigate how multimodal information can be integrated to model complex real-world environments and support design decision-making.</p>
</section>

<section class="wrap" id="works">
  <div class="grid">
%s
  </div>
</section>


</main>
""" % "\n".join(card(p) for p in ENTRIES))
idx.append(FOOT)
open(os.path.join(SITE, "index.html"), "w").write("\n".join(idx))

print("built: index.html, " + ", ".join(p["slug"] for p in ENTRIES))


# -------------------------------------------------------------------- book
# book.html: the whole site as a page-turning book. Every plate image is an
# InDesign spread, so it is cut at the fold: left half on a verso, right half
# on a recto. Text pages (cover, contents, project openers) are set in HTML.
# Page 0 is the cover (a recto); even indices are rectos, odd are versos.
def _img_page(key, side, alt):
    return ('<div class="pg pg--img" data-src="assets/pages/%s.jpg?v=%s" data-side="%s" '
            'role="img" aria-label="%s"></div>' % (key, ASSET_V, side, e(alt)))


def _folio(n, run):
    return '<div class="pg__foot"><span>%s</span><span>%d</span></div>' % (e(run), n)


def build_book():
    pages = []                       # list of HTML strings, one per page
    opener_at = {}                   # project slug -> page index of its opener

    # 0 cover
    covers = "".join('<img src="assets/cards/%s?v=%s" alt="" width="1200" height="1200">'
                     % (p["card"], ASSET_V) for p in ENTRIES)
    pages.append("""<div class="pg pg--cover">
  <p class="pg__eyebrow">Portfolio</p>
  <h1>Zining Liu</h1>
  <div class="cover__grid">%s</div>
  <div class="cover__foot"><span>Selected Works<br>2021&ndash;2026</span><span>SMArchS Computation<br>MIT</span></div>
</div>""" % covers)
    # 1 inside cover: about
    pages.append("""<div class="pg pg--text">
  <p class="pg__eyebrow">About</p>
  <p class="about">I'm a SMArchS Computation student at MIT. My research focuses on artificial intelligence and computational design, with interests in multimodal learning, vision-language models, and agentic systems. I investigate how multimodal information can be integrated to model complex real-world environments and support design decision-making.</p>
  <p class="about__contact"><a href="mailto:ziningl@mit.edu">ziningl@mit.edu</a></p>
</div>""")
    # 2 contents (filled in after page numbers are known)
    pages.append(None)

    for p in ENTRIES:
        if len(pages) % 2 == 0:      # opener must start on a verso
            pages.append('<div class="pg pg--blank"></div>')
        opener_at[p["slug"]] = len(pages)
        meta = "".join("<dt>%s</dt><dd>%s</dd>" % (e(k), v) for k, v in p["meta"])
        pages.append("""<div class="pg pg--text pg--opener">
  <p class="opener__num">%s</p>
  <img class="opener__img" src="assets/cards/%s?v=%s" alt="" width="1200" height="1200">
  <h2>%s</h2>
  <p class="opener__sub">%s</p>
  <dl>%s</dl>
  %s
</div>""" % (p["num"], p["card"], ASSET_V, e(p["title"]), e(p["sub"]), meta, _folio(len(pages), p["title"])))
        first_plate = len(pages) + 1
        items = "".join('<li><span>%s</span><span>%d</span></li>' % (e(lbl), first_plate + 2 * k)
                        for k, (_, lbl, _) in enumerate(p["plates"]))
        body = "".join("<p>%s</p>" % e(t) for t in p["abstract"])
        pages.append("""<div class="pg pg--text pg--abstract">
  <p class="pg__eyebrow">Abstract</p>
  <div class="abstract">%s</div>
  <ol class="pl-list">%s</ol>
  %s
</div>""" % (body, items, _folio(len(pages), p["title"])))
        for pg, lbl, cap in p["plates"]:
            key = "p%02d" % pg if isinstance(pg, int) else pg
            alt = "%s, %s: %s" % (p["title"], lbl, cap)
            pages.append(_img_page(key, "L", alt + " (left half)"))
            pages.append(_img_page(key, "R", alt + " (right half)"))

    # contents
    rows = "".join("""<li><a href="#%d" data-go="%d"><span class="toc__num">%s</span>
      <span class="toc__t">%s<em>%s</em></span><span class="toc__pg">%d</span></a></li>"""
                   % (opener_at[p["slug"]], opener_at[p["slug"]], p["num"], e(p["title"]),
                      e(p["sub"]), opener_at[p["slug"]]) for p in ENTRIES)
    pages[2] = """<div class="pg pg--text">
  <p class="pg__eyebrow">Contents</p>
  <ol class="toc">%s</ol>
</div>""" % rows

    # colophon on a verso, then pad so the back cover is the last verso
    if len(pages) % 2 == 0:
        pages.append('<div class="pg pg--blank"></div>')
    pages.append("""<div class="pg pg--text pg--colophon">
  <p class="pg__eyebrow">Contact</p>
  <p><a href="mailto:ziningl@mit.edu">ziningl@mit.edu</a></p>
  <p class="colophon__small">&copy; Zining Liu 2021&ndash;2026. All rights reserved.<br>Set in Inter Tight.</p>
</div>""")
    pages.append('<div class="pg pg--blank"></div>')
    pages.append("""<div class="pg pg--back"><p>Zining Liu</p><p><a href="mailto:ziningl@mit.edu">ziningl@mit.edu</a></p></div>""")
    assert len(pages) % 2 == 0

    leaves = []
    for i in range(0, len(pages), 2):
        leaves.append('      <div class="leaf">\n        <div class="face face--front">%s</div>\n'
                      '        <div class="face face--back">%s</div>\n      </div>' % (pages[i], pages[i + 1]))

    doc = [head("Zining Liu — Portfolio Book",
                "Selected works of 2021–2026 by Zining Liu, as a page-turning book.")]
    doc[0] = doc[0].replace('<link rel="stylesheet" href="assets/css/site.css">',
                            '<link rel="stylesheet" href="assets/css/site.css">\n'
                            '<link rel="stylesheet" href="assets/css/book.css?v=%s">' % ASSET_V)
    doc.append("""<main class="bk">
  <div class="bk__stage">
    <div class="bk__book" id="book" aria-label="Portfolio book" tabindex="0">
%s
    </div>
  </div>
  <nav class="bk__bar" aria-label="Book controls">
    <button type="button" data-act="prev" aria-label="Previous page">&larr; Prev</button>
    <button type="button" data-act="toc">Contents</button>
    <span class="bk__folio" aria-live="polite"></span>
    <button type="button" data-act="full">Full screen</button>
    <button type="button" data-act="next" aria-label="Next page">Next &rarr;</button>
  </nav>
</main>
<script src="assets/js/book.js?v=%s"></script>
</body>
</html>
""" % ("\n".join(leaves), ASSET_V))
    open(os.path.join(SITE, "book.html"), "w").write("\n".join(doc))
    print("built: book.html (%d pages, %d leaves)" % (len(pages), len(leaves)))


build_book()
