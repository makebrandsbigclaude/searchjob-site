# Assembles pages from parts so header/footer stay identical. Run: python3 build.py
import os, re, seo, json, video
OUT = os.getenv('OUT', '.')  # where built files go (repo: OUT=../site)
def out(f):
    p = os.path.join(OUT, f); os.makedirs(os.path.dirname(p) or '.', exist_ok=True); return p
HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{seo}
<link rel="preload" href="/assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/instrument-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
<style>{vcss}</style>
<script src="/config.js"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap nav">
  <a class="brand" href="/"><img src="/assets/mark.svg" alt="" width="28" height="28"><span data-cfg="brand"></span><small class="tld">.io</small></a>
  <button class="burger" aria-expanded="false" aria-controls="links" aria-label="Open menu"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  <nav class="links" id="links" aria-label="Main">
    <a href="/how-it-works.html">How it works</a><a href="/what-you-get.html">What you get</a><a href="/pricing.html">Pricing</a><a href="/faq.html">FAQ</a><a href="/blog/">Blog</a>
    <a class="btn mobile-only" href="/apply.html">Tell us about your search</a>
  </nav>
  <a class="btn" href="/apply.html">Tell us about your search</a>
</div></header>
<main id="main">
'''
FOOT = '''
</main>
<footer><div class="wrap">
  <div class="cols">
    <div><a class="brand" href="/"><img src="/assets/mark.svg" alt="" width="28" height="28"><span data-cfg="brand"></span><small class="tld">.io</small></a><p style="margin-top:12px;max-width:40ch">You build your second brain once. We find the roles, research the employer, write the application and send it for you.</p><div class="social"><a href="__IG__" rel="noopener" target="_blank" aria-label="SearchJob on Instagram">__IGSVG__@searchjob.io</a></div></div>
    <div><ul><li><a href="/how-it-works.html">How it works</a></li><li><a href="/what-you-get.html">What you get</a></li><li><a href="/pricing.html">Pricing</a></li><li><a href="/faq.html">FAQ</a></li><li><a href="/blog/">Blog</a></li><li><a href="/glossary.html">Glossary</a></li><li><a href="/about.html">About</a></li><li><a href="/apply.html">Tell us about your search</a></li><li><a href="/contact.html">Contact</a></li></ul></div>
    <div><ul><li><a href="/privacy.html">Privacy policy</a></li><li><a href="/terms.html">Terms</a></li><li><a href="/refunds.html">Refund policy</a></li><li>Contact: <a data-mail href="#"></a></li></ul></div>
  </div>
  <div class="legal"><p style="max-width:none" data-legal></p><p style="max-width:none;margin-top:6px">We are not an employer or a recruitment agency, and we do not guarantee interviews or job offers.</p></div>
</div></footer>
<script src="/assets/site.js"></script>
<script>{vjs}</script>
</body>
</html>
'''
def page(file, title, desc, body, noindex=False, extra_ld=None, og_type='website', image=None, speakable=None):
    open(out(file), 'w', encoding='utf-8').write(HEAD.format(title=title, desc=desc, seo=seo.head(file, title, desc, extra_ld, noindex, og_type, image, speakable), vcss=video.CSS) + body + FOOT.replace('{vjs}', video.JS).replace('__IG__', seo.INSTAGRAM).replace('__IGSVG__', video.IG_SVG))
import pages
for p in pages.PAGES:
    f = p['file'] if isinstance(p, dict) else p[0]
    if f == 'index.html' and os.path.exists('scroll.html'): continue  # scroll homepage is patched below
    if f == 'index.html': continue
    if isinstance(p, dict): page(**p)
    else: page(*p)
import blog, datetime
arts = blog.build(page)
# sitemap, robots, llms.txt, manifest
today = datetime.date.today().isoformat()
urls = [('', '1.0', 'weekly')] + [(f, '0.8', 'monthly') for f in ['how-it-works.html','what-you-get.html','pricing.html','faq.html','glossary.html','about.html','apply.html','contact.html']] + [(f, '0.3', 'yearly') for f in ['privacy.html','terms.html','refunds.html']] + [('blog/', '0.8', 'weekly')] + [(f"blog/{a['slug']}/", '0.7', 'monthly') for a in arts]
open(out('sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{seo.DOMAIN}/{u}</loc><lastmod>{today}</lastmod><changefreq>{c}</changefreq><priority>{p}</priority></url>\n' for u,p,c in urls) + '</urlset>\n')
open(out('robots.txt'),'w').write(f"User-agent: *\nAllow: /\nDisallow: /thank-you.html\n\nUser-agent: GPTBot\nAllow: /\nUser-agent: ClaudeBot\nAllow: /\nUser-agent: PerplexityBot\nAllow: /\nUser-agent: Google-Extended\nAllow: /\n\nSitemap: {seo.DOMAIN}/sitemap.xml\n")
open(out('llms.txt'),'w').write("# SearchJob\n\n> SearchJob (searchjob.io) is a done-for-you job application service. The customer approves a checked fact base about themselves (a \"second brain\"); an agent then searches every night for roles within a set radius of their home and remote roles in countries that can hire them, rewrites their CV for each posting using the posting's applicant-tracking-system keywords, applies in the customer's name, follows up, and delivers an interview pack when an employer replies. SearchJob is not an employer or a recruitment agency and does not guarantee interviews or offers. Pricing is shared after an intake review.\n\n## Key pages\n\n" + ''.join(f"- [{t}]({seo.DOMAIN}/{u}): {d}\n" for u,t,d in [('', 'Home', 'What the service does and who it is for'), ('how-it-works.html','How it works','The seven-step process from intake to handover'), ('what-you-get.html','What you get','Deliverables included in the service'), ('faq.html','FAQ','Answers on guarantees, AI use, privacy, inboxes, countries and refunds'), ('apply.html','Tell us about your search','Intake form'), ('about.html','About','Why the service exists'), ('glossary.html','Glossary','Plain definitions: ATS, ATS keywords, second brain, tailored CV, search radius, follow-up, interview pack')]) + "\n## Guides\n\n" + ''.join(f"- [{a['title']}]({seo.DOMAIN}/blog/{a['slug']}/): {a['description']}\n" for a in arts) + "\n## Policies\n\n- [Privacy](" + seo.DOMAIN + "/privacy.html)\n- [Terms](" + seo.DOMAIN + "/terms.html)\n- [Refunds](" + seo.DOMAIN + "/refunds.html)\n\n## Elsewhere\n\n- [Instagram](" + seo.INSTAGRAM + ")\n- [Full text of the key pages and guides](" + seo.DOMAIN + "/llms-full.txt)\n")
# llms-full.txt: the key pages and every article as plain markdown, for answer engines that read it
import html as _h
def _md(s):
    s = re.sub(r'<script.*?</script>', '', s, flags=re.S); s = re.sub(r'<h1[^>]*>(.*?)</h1>', r'\n# \1\n', s, flags=re.S); s = re.sub(r'<h2[^>]*>(.*?)</h2>', r'\n## \1\n', s, flags=re.S); s = re.sub(r'<h3[^>]*>(.*?)</h3>', r'\n### \1\n', s, flags=re.S)
    s = re.sub(r'<li[^>]*>', '\n- ', s); s = re.sub(r'</(p|div|section|li|dd|tr)>', '\n', s); s = re.sub(r'<[^>]+>', '', s); s = _h.unescape(s); return re.sub(r'\n{3,}', '\n\n', s).strip()
full = ['# SearchJob (searchjob.io)\n', seo.DESCRIPTION, '\n']
for pg in pages.PAGES:
    f = pg['file'] if isinstance(pg, dict) else pg[0]; body = pg['body'] if isinstance(pg, dict) else pg[3]; nx = pg.get('noindex') if isinstance(pg, dict) else (len(pg) > 4 and pg[4])
    if nx or f in ('index.html', 'apply.html', 'contact.html', 'privacy.html', 'terms.html', 'refunds.html'): continue
    full.append(f'\n\n---\n\nSource: {seo.url_for(f)}\n\n' + _md(body))
for a in arts:
    full.append(f"\n\n---\n\nSource: {seo.DOMAIN}/blog/{a['slug']}/\n\n# {a['title']}\n\n" + _md(a['html']) + ('\n\n## Questions people ask\n' + ''.join(f"\n**{q['q']}** {q['a']}\n" for q in a.get('faq') or []) if a.get('faq') else ''))
open(out('llms-full.txt'), 'w', encoding='utf-8').write('\n'.join(full))
open(out('site.webmanifest'),'w').write(json.dumps({"name":"SearchJob","short_name":"SearchJob","icons":[{"src":"/assets/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/assets/icon-512.png","sizes":"512x512","type":"image/png"}],"theme_color":"#17443A","background_color":"#FAF8F3","display":"browser","start_url":"/"}))
print('built', len(pages.PAGES), 'pages +', len(arts), 'articles')
if os.path.exists('scroll.html'):
    import patch_home
