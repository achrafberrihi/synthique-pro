"""Builds the keyword landing pages in public/ from the content below.
Run: python3 tools/build_landing.py
"""
import html
import json
import os

SITE = "https://synthique.xyz"
UPDATED = "2026-12-06"
ROOT = os.path.join(os.path.dirname(__file__), "..", "public")

PAGES = [
    {
        "slug": "darija-ai-training-data",
        "title": "Darija AI Training Data | Moroccan Arabic | Synthique AI",
        "description": "Moroccan Darija AI training data by native speakers: LLM evaluation, RLHF, SFT, speech transcription and NLP annotation, including Darija-French code-switching.",
        "kicker": "Moroccan Darija · Synthique AI",
        "h1": "Darija AI training data, written and checked by native speakers",
        "lead": "Synthique AI builds Moroccan Darija training data for LLMs, speech and NLP models: instruction and preference data, evaluation, transcription and annotation, produced in Casablanca by people who speak Darija every day.",
        "service": "Moroccan Darija AI training data",
        "sections": [
            ("What is Darija AI training data?",
             ["Darija AI training data is text, speech and evaluation data in Moroccan Arabic used to train or test AI models. Darija is the everyday spoken language of Morocco. It differs from Modern Standard Arabic in vocabulary, grammar and pronunciation, it borrows heavily from French, Spanish and Amazigh, and it is often written in Latin script (Arabizi) as well as Arabic script.",
              "Because most public Arabic data is formal MSA, models trained on it struggle with real Moroccan users. Dedicated Darija data closes that gap."]),
            ("Darija data we deliver",
             None,
             ["<strong>LLM evaluation &amp; RLHF:</strong> preference ranking, rubric scoring and red-teaming of model answers written in Darija",
              "<strong>SFT and instruction data:</strong> prompts and reference answers written natively in Darija, in Arabic script or Arabizi",
              "<strong>Speech data:</strong> Darija ASR transcription and QA, TTS scripts, accent and code-switch tagging",
              "<strong>NLP annotation:</strong> named entities, intent, sentiment, Q&amp;A and summarization in Darija",
              "<strong>Domain data:</strong> customer service, banking, telecom and healthcare dialogues, including synthetic, privacy-safe medical conversations"]),
            ("Darija-French code-switching",
             ["Moroccans switch between Darija, French and sometimes English inside one sentence. We tag code-switching as signal, not noise: annotators mark language spans, keep the original spelling and follow guidelines that match how people really write and speak, on social media, in call centres and in messaging apps."]),
            ("How a Darija project runs",
             None,
             ["Scoping call, NDA and data specification",
              "Guidelines and a pilot batch of 100 to 500 items",
              "Production with three-pass annotation and live QA",
              "100% lead review and inter-annotator agreement checks (target ≥ 0.85)",
              "PII scrubbing and encrypted delivery in JSON, JSONL, CSV or your format"]),
        ],
        "faq": [
            ("Do you write Darija in Arabic script or Latin script?", "Both. We deliver Darija in Arabic script, in Latin script (Arabizi) or in both, following your guidelines."),
            ("Can you transcribe Darija speech?", "Yes. Native transcribers produce verbatim or clean Darija transcripts, with speaker, accent and code-switch tags when needed."),
            ("How fast can a Darija pilot start?", "Most projects start with a pilot of 100 to 500 items; our standard delivery cycle is 14 days."),
        ],
    },
    {
        "slug": "arabic-dialect-ai-training-data",
        "title": "Arabic Dialect AI Training Data (50+) | Synthique AI",
        "description": "Human-expert AI training data in 50+ Arabic dialects: Maghrebi, Gulf, Levantine, Egyptian and Iraqi. LLM evaluation, RLHF, SFT, speech and NLP annotation.",
        "kicker": "Arabic dialects · Synthique AI",
        "h1": "Arabic dialect AI training data, with a native lead for every dialect",
        "lead": "Synthique AI produces training and evaluation data across 50+ Arabic dialects for teams building LLMs, speech and NLP models. Each dialect is handled by native speakers, with agreement reported per dialect.",
        "service": "Arabic dialect AI training data",
        "sections": [
            ("Why Arabic dialect data matters",
             ["Arabic is not one language in practice. People speak and write in their own dialect, and those dialects differ a lot from Modern Standard Arabic and from each other. A model that handles MSA well can still fail on a Moroccan, Emirati or Egyptian user. Dialect-specific data is how you measure and fix that."]),
            ("Dialects we cover",
             None,
             ["<strong>Maghrebi:</strong> Moroccan Darija, Algerian, Tunisian, Libyan, Hassaniya",
              "<strong>Gulf:</strong> Khaliji, Hijazi, Najdi, Emirati, Qatari, Kuwaiti, Omani",
              "<strong>Levant, Nile &amp; Iraq:</strong> Syrian, Lebanese, Palestinian, Jordanian, Egyptian, Sudanese, Iraqi",
              "<strong>Modern Standard Arabic</strong>, plus Arabizi and Arabic-French or Arabic-English code-switching"]),
            ("Data types",
             None,
             ["LLM evaluation and RLHF: preference ranking, rubric scoring, safety and red-teaming per dialect",
              "SFT and instruction data written natively in each dialect",
              "ASR transcription, TTS scripts and recordings, diarization",
              "NER, intent, sentiment, Q&amp;A, summarization and content moderation",
              "Synthetic, privacy-safe data, such as Arabic medical dialogues and clinical records"]),
            ("Quality you can audit",
             ["Every batch goes through three-pass annotation and 100% lead review. We target 95%+ QA acceptance and inter-annotator agreement of at least 0.85, and we report it per dialect so you can see where a model or a dataset is weaker. Projects run under NDA, with PII scrubbing, GDPR-aligned processing and Moroccan Law 09-08."]),
        ],
        "faq": [
            ("How many Arabic dialects do you cover?", "More than 50 Arabic dialects and varieties across the Maghreb, the Gulf, the Levant, Egypt, Sudan and Iraq, plus Modern Standard Arabic."),
            ("Can you mix dialects in one dataset?", "Yes. We can balance a dataset across dialects and label each item with its dialect, so you can evaluate performance dialect by dialect."),
            ("What formats do you deliver?", "JSON, JSONL, CSV, CoNLL, CVAT, Labelbox or your own format."),
        ],
    },
    {
        "slug": "data-annotation-casablanca",
        "title": "Data Annotation in Casablanca, Morocco | Synthique AI",
        "description": "AI data annotation company in Casablanca, Morocco: text, speech and image labeling, LLM evaluation and RLHF in Arabic dialects, French and English.",
        "kicker": "Casablanca, Morocco · Synthique AI",
        "h1": "Data annotation in Casablanca for AI teams worldwide",
        "lead": "Synthique AI is a data annotation and AI training-data company based in Casablanca, Morocco. We label text, speech and images and evaluate LLMs in Arabic dialects, French and English, for AI teams in Europe, the Gulf and North America.",
        "service": "Data annotation services in Casablanca, Morocco",
        "sections": [
            ("Why annotate in Casablanca",
             None,
             ["<strong>Languages:</strong> native Darija, Arabic dialects and French, with strong English, in one team",
              "<strong>Time zone:</strong> UTC+0/+1, close to European working hours",
              "<strong>Compliance:</strong> processing aligned with the GDPR and Moroccan Law 09-08, under NDA",
              "<strong>Cost and quality:</strong> experienced annotators with lead review on every batch"]),
            ("Annotation services",
             None,
             ["Text and NLP: NER, intent, sentiment, classification, Q&amp;A, summarization, SFT data",
              "LLM evaluation and RLHF: preference ranking, rubric scoring, red-teaming",
              "Speech: ASR transcription and QA, TTS data, diarization, accent tagging",
              "Computer vision: bounding boxes, segmentation, keypoints, OCR, video and LiDAR",
              "Content moderation in Arabic, French and English with cultural context"]),
            ("Our process",
             ["Projects start with a scoping call, an NDA and a data specification, then a pilot batch of 100 to 500 items to validate guidelines. Production runs with three-pass annotation, live QA and 100% lead review, followed by PII scrubbing and encrypted delivery. Our standard delivery cycle is 14 days."]),
            ("Team experience",
             ["Our leads have delivered AI-data and LLM-evaluation work on programs run through Scale AI, SuperAnnotate, Snorkel AI and Uber AI Solutions. These names show where team members worked, not client endorsements."]),
        ],
        "faq": [
            ("Where is Synthique based?", "Synthique AI is based in Casablanca, Morocco, and works with AI teams worldwide."),
            ("Do you work with clients outside Morocco?", "Yes. We work remotely with teams in Europe, the Gulf and North America, with delivery by secure transfer."),
            ("What annotation tools do you use?", "We work in your tool or ours, including CVAT and Labelbox, and deliver in JSON, JSONL, CSV, CoNLL or your format."),
        ],
    },
]

HEAD_FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">'
CSS = """*{box-sizing:border-box}body{margin:0;background:#07070d;color:#e8e8f0;font-family:Inter,sans-serif;font-size:17px;line-height:1.65}
a{color:#c4b5fd;text-decoration:none}a:hover{color:#fff}
.w{max-width:900px;margin:0 auto;padding:0 28px}
header{border-bottom:1px solid #1c1c2b}header .w{max-width:1200px;display:flex;align-items:center;gap:24px;padding:20px 28px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;color:#fff;font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:20px}
header nav{margin-left:auto;display:flex;gap:22px;font-size:15px;flex-wrap:wrap}header nav a{color:#a9abc2}
.cta{background:#8b5cf6;color:#fff!important;font-weight:600;padding:12px 22px;border-radius:999px;display:inline-block}
.crumb{font-size:14px;color:#8486a0;margin:40px 0 0}.crumb a{color:#a9abc2}
.k{font-family:'JetBrains Mono',monospace;font-size:13px;letter-spacing:2px;text-transform:uppercase;color:#a78bfa;margin:28px 0 0}
h1{font-family:'Space Grotesk',sans-serif;font-size:clamp(34px,5vw,56px);line-height:1.05;letter-spacing:-1.5px;color:#fff;margin:14px 0 18px}
.lead{font-size:20px;color:#b4b6cb;margin:0 0 28px}
h2{font-family:'Space Grotesk',sans-serif;font-size:28px;color:#fff;margin:56px 0 12px;letter-spacing:-.5px}
p,li{color:#c3c5d8}ul{padding-left:22px}li{margin:6px 0}
details{border:1px solid #1c1c2b;border-radius:14px;padding:16px 20px;background:#0b0a16;margin:10px 0}
summary{cursor:pointer;font-family:'Space Grotesk',sans-serif;font-weight:600;color:#fff;font-size:18px}
.box{border:1px solid #2e2550;border-radius:22px;background:#110d24;padding:36px;margin:64px 0 80px}
.box h2{margin-top:0}
.rel a{display:inline-block;margin:6px 14px 6px 0}
@media(max-width:720px){header nav{display:none}}
footer{border-top:1px solid #1c1c2b}footer .w{max-width:1200px;display:flex;flex-wrap:wrap;gap:14px 28px;padding:30px 28px;font-size:14px;color:#8486a0}footer a{color:#a9abc2}
"""
LOGO = '<svg width="30" height="30" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="40" fill="none" stroke="#8b5cf6" stroke-width="6"></circle><path d="M72 21 C52 21 34 29 33 46 C33 53 59 48 66 54 C72 62 60 79 36 79" fill="none" stroke="#a78bfa" stroke-width="9" stroke-linecap="round"></path><circle cx="51" cy="50" r="5" fill="#22c3dc"></circle><circle cx="36" cy="79" r="5.5" fill="#10b981"></circle><circle cx="72" cy="21" r="5.5" fill="#8b5cf6"></circle></svg>'


def strip(s):
    return html.unescape(s.replace("<strong>", "").replace("</strong>", ""))


def build(pg):
    url = f"{SITE}/{pg['slug']}"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": pg["title"], "description": pg["description"],
         "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#org"}, "inLanguage": "en",
         "dateModified": UPDATED, "breadcrumb": {"@id": url + "#breadcrumb"}},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Synthique AI", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": pg["h1"].split(",")[0], "item": url}]},
        {"@type": "Service", "name": pg["service"], "serviceType": pg["service"], "description": pg["description"],
         "provider": {"@type": "Organization", "@id": SITE + "/#org", "name": "Synthique", "alternateName": "Synthique AI", "url": SITE + "/"},
         "areaServed": "Worldwide", "url": url},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pg["faq"]]},
    ]}
    body = []
    for sec in pg["sections"]:
        title, paras = sec[0], sec[1]
        body.append(f"<h2>{title}</h2>")
        if paras:
            body += [f"<p>{p}</p>" for p in paras]
        if len(sec) > 2:
            body.append("<ul>" + "".join(f"<li>{li}</li>" for li in sec[2]) + "</ul>")
    faq = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in pg["faq"])
    others = "".join(f'<a href="/{o["slug"]}">{o["h1"].split(",")[0]}</a>' for o in PAGES if o is not pg)
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(pg['title'])}</title>
<meta name="description" content="{html.escape(pg['description'])}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="Synthique AI">
<meta property="og:title" content="{html.escape(pg['title'])}">
<meta property="og:description" content="{html.escape(pg['description'])}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE}/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#07070d">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{HEAD_FONTS}
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(',', ':'))}</script>
</head>
<body>
<header><div class="w"><a class="brand" href="/">{LOGO}Synthique AI</a>
<nav><a href="/#services">Services</a><a href="/#languages">Languages</a><a href="/#process">Process</a><a href="/#faq">FAQ</a></nav>
<a class="cta" href="/#contact">Start a pilot</a></div></header>
<main class="w">
<p class="crumb"><a href="/">Synthique AI</a> › {html.escape(pg['h1'].split(',')[0])}</p>
<p class="k">{html.escape(pg['kicker'])}</p>
<h1>{html.escape(pg['h1'])}</h1>
<p class="lead">{html.escape(pg['lead'])}</p>
<a class="cta" href="/#contact">Start with a pilot batch</a>
{''.join(body)}
<h2>Frequently asked questions</h2>
{faq}
<div class="box"><h2>Start with a pilot batch</h2><p>Tell us the data type, volume, dialects and timeline. We reply within 24 hours.</p><p><a class="cta" href="/#contact">Contact Synthique AI</a> &nbsp; <a href="mailto:hello@synthique.xyz">hello@synthique.xyz</a></p>
<p class="rel">Related: {others}</p></div>
</main>
<footer><div class="w"><strong style="color:#fff">Synthique AI</strong><span>© 2026 · Casablanca, Morocco</span><a href="/">Home</a><a href="/privacy">Privacy</a><span>Last updated: <time datetime="{UPDATED}">December 6, 2026</time></span><a href="mailto:hello@synthique.xyz">hello@synthique.xyz</a><a href="https://www.linkedin.com/company/synthique-ai">LinkedIn</a></div></footer>
<!-- Cloudflare Web Analytics --><script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "0f3ce0e1a7d84aac93772c4f915f9d79"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""
    with open(os.path.join(ROOT, pg["slug"] + ".html"), "w", encoding="utf-8") as f:
        f.write(doc)
    return url


if __name__ == "__main__":
    for pg in PAGES:
        print(build(pg))
