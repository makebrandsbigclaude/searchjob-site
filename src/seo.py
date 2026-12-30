# Shared SEO/AEO head fragments and schema helpers. Imported by build.py, blog.py and patch_home.py.
import json, re
DOMAIN = 'https://searchjob.io'
INSTAGRAM = 'https://www.instagram.com/searchjob.io/'
SOCIAL = [INSTAGRAM]  # add LinkedIn page, Facebook page and X when they exist
DESCRIPTION = ("A done-for-you job application service. We build your second brain, then an agent finds roles near you and remote anywhere, "
               "rewrites your CV for each with its ATS keywords and applies in your name every night.")
ORG = {"@context": "https://schema.org", "@graph": [
    {"@type": "Organization", "@id": DOMAIN + "/#org", "name": "SearchJob", "alternateName": "SearchJob.io", "url": DOMAIN + "/",
     "logo": {"@type": "ImageObject", "url": DOMAIN + "/assets/icon-512.png", "width": 512, "height": 512},
     "description": DESCRIPTION, "sameAs": SOCIAL,
     "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "url": DOMAIN + "/contact.html", "availableLanguage": "en"}},
    {"@type": "WebSite", "@id": DOMAIN + "/#site", "url": DOMAIN + "/", "name": "SearchJob", "publisher": {"@id": DOMAIN + "/#org"}, "inLanguage": "en"},
    {"@type": "Service", "@id": DOMAIN + "/#service", "name": "Automated job application service", "serviceType": "Job application service",
     "alternateName": ["Done-for-you job search", "Reverse recruiting service"],
     "provider": {"@id": DOMAIN + "/#org"}, "areaServed": "Worldwide", "audience": {"@type": "Audience", "audienceType": "Job seekers"},
     "description": ("Nightly job search within a radius of your home plus remote roles anywhere, a CV rewritten for every posting with its "
                     "applicant-tracking-system keywords, applications sent in your name with follow-ups, and an interview pack for every reply."),
     "offers": {"@type": "Offer", "availability": "https://schema.org/LimitedAvailability", "url": DOMAIN + "/apply.html",
                "priceSpecification": {"@type": "PriceSpecification", "description": "Quoted after an intake review"}}}]}


def strip(html):
    return re.sub(r'<[^>]+>', '', html).replace('&amp;', '&').replace('&nbsp;', ' ').strip()


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in items if strip(a)]}


def breadcrumb_ld(trail):
    """trail: list of (name, url-path) ending with the current page."""
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + '/' + p} for i, (n, p) in enumerate(trail)]}


def howto_ld(name, description, steps, total_time=None):
    """steps: list of (name, text)."""
    d = {"@context": "https://schema.org", "@type": "HowTo", "name": name, "description": description,
         "step": [{"@type": "HowToStep", "position": i + 1, "name": n, "text": strip(t)} for i, (n, t) in enumerate(steps)]}
    if total_time: d["totalTime"] = total_time
    return d


def video_ld(name, description, path, poster, duration_iso, upload_date, page):
    return {"@context": "https://schema.org", "@type": "VideoObject", "name": name, "description": description,
            "thumbnailUrl": [DOMAIN + poster], "contentUrl": DOMAIN + path, "uploadDate": upload_date, "duration": duration_iso,
            "publisher": {"@id": DOMAIN + "/#org"}, "inLanguage": "en", "isFamilyFriendly": True,
            "mainEntityOfPage": DOMAIN + '/' + page, "width": 720, "height": 1280}


def terms_ld(name, description, terms, page):
    """terms: list of (term, definition)."""
    return {"@context": "https://schema.org", "@type": "DefinedTermSet", "@id": DOMAIN + '/' + page + '#terms', "name": name,
            "description": description, "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t, "description": strip(d),
                                                            "inDefinedTermSet": DOMAIN + '/' + page + '#terms', "url": DOMAIN + '/' + page + '#' + slug(t)} for t, d in terms]}


def webpage_ld(file, title, desc, speakable=None):
    d = {"@context": "https://schema.org", "@type": "WebPage", "@id": url_for(file) + '#page', "url": url_for(file), "name": title,
         "description": desc, "isPartOf": {"@id": DOMAIN + "/#site"}, "about": {"@id": DOMAIN + "/#service"}, "inLanguage": "en"}
    if speakable: d["speakable"] = {"@type": "SpeakableSpecification", "cssSelector": speakable}
    return d


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def url_for(file):
    return DOMAIN + '/' + ('' if file == 'index.html' else file.replace('/index.html', '/'))


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'


def head(file, title, desc, extra_ld=None, noindex=False, og_type='website', image=None, speakable=None):
    image = image or (DOMAIN + '/assets/og.png')
    url = url_for(file)
    out = ''
    if noindex:
        out += '<meta name="robots" content="noindex,nofollow">\n'
    else:
        out += '<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large,max-video-preview:-1">\n'
        out += f'<link rel="canonical" href="{url}">\n'
    out += (f'<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="{og_type}">'
            f'<meta property="og:url" content="{url}"><meta property="og:site_name" content="SearchJob"><meta property="og:locale" content="en_GB">'
            f'<meta property="og:image" content="{image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">\n'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{image}">\n'
            '<link rel="icon" href="/assets/mark.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><meta name="theme-color" content="#17443A">\n')
    out += ld(ORG) + '\n'
    if not noindex:
        out += ld(webpage_ld(file, title, desc, speakable)) + '\n'
    if extra_ld:
        if isinstance(extra_ld, list):
            for e in extra_ld: out += ld(e) + '\n'
        else:
            out += ld(extra_ld) + '\n'
    return out
