# Applies SEO head, preloader, hero copy and FAQ block to scroll.html -> index.html. Run after build.py.
import re, seo, json, pages, video
h = open('scroll.html', encoding='utf-8').read()
TITLE = 'SearchJob: a job-search agent that applies for you nightly'
DESC = 'We build your second brain, then an agent finds roles near you and remote, rewrites your CV per posting with its ATS keywords and applies in your name. You answer the replies.'
HOME_FAQ = [
 ("Do you really apply for me?", "Yes. Once you approve your second brain, the agent finds roles every night, writes each application from your facts and sends it in your name, by email or through the employer's form. You see everything in your tracker."),
 ("Where do you look for roles?", "Within the commute radius you set around your home for on-site and hybrid roles, and in any country that can hire you for remote roles. Anything outside both is filtered out."),
 ("Do you change my CV?", "For every job. We take the terms the employer's applicant tracking system scans for out of the posting and rewrite your summary, skills and bullet points around the ones that are true for you."),
 ("Do you guarantee a job?", "No. Employers decide. We guarantee the work: every suitable role, every night, researched, written for and applied to in your name, with follow-ups."),
 ("What does it cost?", "Pricing is shared after we read your intake and confirm we can run your field, so you know the full cost before you decide. Asking costs nothing."),
]
# head
h = re.sub(r'<title>.*?</title>\n<meta name="description" content="[^"]*">\n<meta property="og:title".*?\n<link rel="icon" href="assets/mark.svg">\n',
  f'<title>{TITLE}</title>\n<meta name="description" content="{DESC}">\n' + seo.head('index.html', TITLE, DESC, [seo.faq_ld(HOME_FAQ), video.video_ld('index.html')], speakable=['#h1', '#hero .sub']), h, count=1, flags=re.S)
h = h.replace('<script src="config.js"></script>', '<script src="/config.js"></script>').replace('src="assets/mark.svg"', 'src="/assets/mark.svg"')
# preloader css + markup + js
h = h.replace('</style>\n</head>', '''#boot{position:fixed;inset:0;z-index:200;background:var(--green);display:grid;place-items:center;transition:opacity .5s var(--ease),visibility .5s}#boot.off{opacity:0;visibility:hidden}#boot svg{width:min(32vw,150px);height:auto}#boot .t{position:absolute;bottom:12%;left:0;right:0;text-align:center;color:#FAF8F3;font-family:Fraunces,Georgia,serif;font-size:1.25rem;opacity:0;animation:bootT .6s .4s var(--ease) forwards}@keyframes bootT{to{opacity:.9}}
@media (prefers-reduced-motion:reduce){#boot{display:none}}
</style>
</head>''', 1)
anim = open('assets/mark-anim.svg').read()
for a,b in [('sjsweep 1.6s linear 2','sjsweep 1.6s linear 1'),('sjblip 1.6s ease-out 2','sjblip 1.6s ease-out 1'),('sjcard 1.6s ease 2','sjcard 1.6s ease 1'),('sjscan 1.6s linear 2','sjscan 1.6s linear 1'),('sjfadeout .4s 3.2s','sjfadeout .4s 1.6s'),('sjringon .5s 3.3s','sjringon .5s 1.7s'),('sjdraw 1s .15s','sjdraw 1s .15s'),('sjdraw .9s 3.35s','sjdraw .9s 1.75s'),('sjdraw .8s 3.9s','sjdraw .8s 2.3s'),('sjpop .4s 4.5s','sjpop .4s 2.9s')]: anim = anim.replace(a,b)
boot = '<div id="boot" aria-hidden="true">' + anim + '<p class="t">Searching roles near you and remote.</p></div>\n'
h = h.replace('<body>\n', '<body>\n' + boot, 1)
h = h.replace('<script>', '''<script>(function(){var b=document.getElementById('boot');if(!b)return;var seen=false;try{seen=sessionStorage.getItem('sjboot')==='1';}catch(e){}if(seen||matchMedia('(prefers-reduced-motion: reduce)').matches||matchMedia('(max-width: 760px)').matches||matchMedia('(pointer: coarse)').matches){b.remove();return;}var off=function(){b.classList.add('off');try{sessionStorage.setItem('sjboot','1');}catch(e){}setTimeout(function(){b.remove();},600);};var t=b.querySelector(".t");setTimeout(function(){t.textContent="Found. Writing your application.";},1900);setTimeout(off,3400);})();</script>
<script>''', 1)
# hero copy: shorter paragraph, two CTAs, free-to-ask line
h = h.replace('<p class="sub">We build you a second brain and an agent that runs on it. Every night it finds the roles near your home and remote anywhere, rewrites your CV for each one with the keywords it is scanned for, applies in your name and follows up. You touch it once: when a recruiter replies. Expect multiple offers from multiple companies once it is running.</p>',
 '<p class="sub">We build your second brain and an agent that runs on it. Every night it finds roles near your home and remote anywhere, rewrites your CV for each with its ATS keywords, and applies in your name. You reply to the interest. Expect multiple offers from multiple companies once it is running.</p>')
h = h.replace('<div class="ctas"><a class="btn" href="apply.html">Tell us about your search</a><a class="btn ghost" data-calendly href="#" hidden>Book a 15-minute call</a><a class="btn ghost" href="#build">See what we build</a></div>\n    <p class="fine">For people who have sent hundreds of applications and heard nothing, and for people who want a better job than the one they have.</p>',
 '<div class="ctas"><a class="btn" href="apply.html">Tell us about your search</a><a class="btn ghost" data-calendly href="#" hidden>Book a 15-minute call</a><a class="btn ghost nocal" href="#build">See what we build</a></div>\n    <p class="fine">Asking costs nothing. We read your intake, tell you honestly whether we can run your field, and only then talk about price.</p>')
# video section between the marquee and the first section
h = h.replace('<section id="filter">', video.section('Thirty seconds on how it works', 'The whole night, from the pile of unanswered applications to the reply in your inbox. Captions are on, so it works on mute.', ['Roles within your radius, and remote anywhere', 'A CV rewritten for every single posting', 'Applied in your name, followed up twice', 'You answer the recruiter and nothing else'], cta_href='apply.html', idx='v1') + '\n<section id="filter">', 1)
h = h.replace('</style>\n</head>', '#watch{padding:clamp(60px,9vw,120px) 0;background:var(--white)}#watch .watch-copy p{color:var(--ink-2);max-width:52ch}' + video.CSS + '</style>\n</head>', 1)
h = h.replace('</body>', '<script>' + video.JS + '</script>\n</body>', 1)
# footer: instagram
h = h.replace('<div><a class="brand" href="#"><img src="/assets/mark.svg" alt="">SearchJob<small>.io</small></a></div>', '<div><a class="brand" href="#"><img src="/assets/mark.svg" alt="">SearchJob<small>.io</small></a><div class="social" style="margin-top:12px"><a href="' + seo.INSTAGRAM + '" rel="noopener" target="_blank" aria-label="SearchJob on Instagram" style="display:inline-flex;align-items:center;gap:8px;font-weight:600;text-decoration:none">' + video.IG_SVG.replace('<svg ', '<svg style="width:20px;height:20px" ') + '@searchjob.io</a></div></div>', 1)
# nav: add Blog
h = h.replace('<a href="faq.html">FAQ</a><a class="btn" href="apply.html">', '<a href="faq.html">FAQ</a><a href="/blog/">Blog</a><a class="btn" href="apply.html">')
# FAQ block before #cta
faq_html = ''.join(f'<details class="reveal"><summary>{q}</summary><div class="a">{a}</div></details>' for q,a in HOME_FAQ)
h = h.replace('<section id="cta">', f'''<section id="faq"><div class="wrap two">
  <div><h2 class="reveal">Questions people ask first</h2><p class="reveal"><a href="faq.html">All questions and answers</a> · <a href="/blog/">Job search guides</a></p></div>
  <div class="faqs">{faq_html}</div>
</div></section>
<section id="cta">''', 1)
h = h.replace('</style>\n#boot', '#faq{padding:clamp(60px,9vw,120px) 0}#faq .faqs details{border-top:1px solid var(--line);padding:16px 0}#faq .faqs details:last-child{border-bottom:1px solid var(--line)}#faq summary{font-family:Fraunces,Georgia,serif;font-size:1.3rem;cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:16px}#faq summary::after{content:"+";color:var(--amber);font-size:1.4rem}#faq details[open] summary::after{content:"–"}#faq .a{padding-top:10px;color:var(--ink-2);max-width:60ch}\n#boot', 1)
import os
op = os.path.join(os.getenv('OUT', '.'), 'index.html')
open(op, 'w', encoding='utf-8').write(h)
print('home patched', 'boot' in h, h.count('ld+json'))
