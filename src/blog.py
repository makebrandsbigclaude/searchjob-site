# Builds /blog/ from articles/*.md (front matter: title, slug, description, date, faq). Run via build.py.
import os, glob, json, yaml, markdown, seo, datetime
def load():
    arts = []
    for f in sorted(glob.glob('articles/*.md')):
        raw = open(f, encoding='utf-8').read()
        _, fm, body = raw.split('---', 2)
        meta = yaml.safe_load(fm)
        meta['html'] = markdown.markdown(body, extensions=['tables', 'sane_lists'])
        meta['words'] = len(body.split())
        arts.append(meta)
    arts.sort(key=lambda a: str(a['date']), reverse=True)
    return arts
def article_ld(a):
    url = f"{seo.DOMAIN}/blog/{a['slug']}/"
    return {"@context":"https://schema.org","@type":"Article","headline":a['title'],"description":a['description'],"datePublished":str(a['date']),"dateModified":str(a.get('updated', a['date'])),
            "author":{"@type":"Organization","name":"SearchJob","url":seo.DOMAIN+"/"},"publisher":{"@id":seo.DOMAIN+"/#org"},"mainEntityOfPage":url,"image":seo.DOMAIN+"/assets/og.png","wordCount":a['words']}
def build(page):
    arts = load()
    os.makedirs('blog', exist_ok=True)
    cards = ''.join(f'<article class="tile"><p class="date">{datetime.date.fromisoformat(str(a["date"])).strftime("%d %b %Y")} · {max(1, a["words"]//220)} min read</p><h2><a href="/blog/{a["slug"]}/">{a["title"]}</a></h2><p>{a["description"]}</p></article>' for a in arts)
    page('blog/index.html', 'Job search guides from SearchJob', 'Practical guides on ATS keywords, search radius, follow-up and running a job search that gets replies.',
         f'<div class="wrap intro"><h1>Job search guides</h1><p>What we have learned running automated job searches, written so you can use it with or without us.</p></div><section class="tight"><div class="wrap"><div class="grid3 blog">{cards}</div></div></section>')
    for a in arts:
        os.makedirs(f"blog/{a['slug']}", exist_ok=True)
        faq = a.get('faq') or []
        faq_html = ''.join(f'<details><summary>{q["q"]}</summary><div class="a">{q["a"]}</div></details>' for q in faq)
        ld = [article_ld(a)] + ([seo.faq_ld([(q['q'], q['a']) for q in faq])] if faq else [])
        body = (f'<article class="wrap post"><p class="date">{datetime.date.fromisoformat(str(a["date"])).strftime("%d %B %Y")}</p><h1>{a["title"]}</h1>{a["html"]}'
                + (f'<h2>Questions people ask</h2>{faq_html}' if faq else '')
                + '<aside class="cta-box"><h3>Want this run for you?</h3><p>Tell us about your search. We reply within a day and say honestly whether we can build it for you.</p><a class="btn" href="/apply.html">Tell us about your search</a></aside></article>')
        page(f"blog/{a['slug']}/index.html", a['title'], a['description'], body, extra_ld=ld, og_type='article')
    return arts
