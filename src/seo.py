# Shared SEO/AEO head fragments. Imported by build.py and patch_home.py.
import json, re
DOMAIN = 'https://searchjob.io'
ORG = {"@context":"https://schema.org","@graph":[
 {"@type":"Organization","@id":DOMAIN+"/#org","name":"SearchJob","url":DOMAIN+"/","logo":DOMAIN+"/assets/icon-512.png",
  "description":"A done-for-you job application service. We build your second brain, then an agent finds roles near you and remote anywhere, rewrites your CV for each with its ATS keywords and applies in your name every night.",
  "contactPoint":{"@type":"ContactPoint","contactType":"customer support","url":DOMAIN+"/contact.html"}},
 {"@type":"WebSite","@id":DOMAIN+"/#site","url":DOMAIN+"/","name":"SearchJob","publisher":{"@id":DOMAIN+"/#org"}},
 {"@type":"Service","@id":DOMAIN+"/#service","name":"Automated job application service","serviceType":"Job application service","provider":{"@id":DOMAIN+"/#org"},"areaServed":"Worldwide",
  "description":"Nightly job search within a radius of your home plus remote roles anywhere, a CV rewritten for every posting with its applicant-tracking-system keywords, applications sent in your name with follow-ups, and an interview pack for every reply.",
  "offers":{"@type":"Offer","availability":"https://schema.org/LimitedAvailability","url":DOMAIN+"/apply.html"}}]}
def strip(html): return re.sub(r'<[^>]+>', '', html).replace('&amp;','&').strip()
def faq_ld(items):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":strip(q),"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in items if strip(a)]}
def ld(obj): return '<script type="application/ld+json">'+json.dumps(obj,ensure_ascii=False)+'</script>'
def head(file, title, desc, extra_ld=None, noindex=False, og_type='website', image=None):
    image = image or (DOMAIN + '/assets/og.png')
    url = DOMAIN + '/' + ('' if file=='index.html' else file.replace('/index.html','/'))
    out = ''
    if noindex: out += '<meta name="robots" content="noindex">\n'
    else: out += f'<link rel="canonical" href="{url}">\n'
    out += (f'<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="{og_type}">'
            f'<meta property="og:url" content="{url}"><meta property="og:site_name" content="SearchJob"><meta property="og:image" content="{image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">\n'
            '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="'+title+'"><meta name="twitter:description" content="'+desc+'"><meta name="twitter:image" content="'+DOMAIN+'/assets/og.png">\n'
            '<link rel="icon" href="/assets/mark.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><meta name="theme-color" content="#17443A">\n')
    out += ld(ORG) + '\n'
    if extra_ld: out += ld(extra_ld) + '\n'
    return out
