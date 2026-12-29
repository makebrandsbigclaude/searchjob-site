# Assembles pages from parts so header/footer stay identical. Run: python3 build.py
import os
HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="icon" href="assets/mark.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
<script src="config.js"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap nav">
  <a class="brand" href="index.html"><img src="assets/mark.svg" alt="" width="28" height="28"><span data-cfg="brand"></span><small class="tld">.io</small></a>
  <button class="burger" aria-expanded="false" aria-controls="links">Menu</button>
  <nav class="links" id="links" aria-label="Main">
    <a href="how-it-works.html">How it works</a><a href="what-you-get.html">What you get</a><a href="pricing.html">Pricing</a><a href="faq.html">FAQ</a>
    <a class="btn mobile-only" href="apply.html">Tell us about your search</a>
  </nav>
  <a class="btn" href="apply.html">Tell us about your search</a>
</div></header>
<main id="main">
'''
FOOT = '''
</main>
<footer><div class="wrap">
  <div class="cols">
    <div><a class="brand" href="index.html"><img src="assets/mark.svg" alt="" width="28" height="28"><span data-cfg="brand"></span><small class="tld">.io</small></a><p style="margin-top:12px;max-width:40ch">You build your second brain once. We find the roles, research the employer, write the application and send it for you.</p></div>
    <div><ul><li><a href="how-it-works.html">How it works</a></li><li><a href="what-you-get.html">What you get</a></li><li><a href="pricing.html">Pricing</a></li><li><a href="faq.html">FAQ</a></li><li><a href="about.html">About</a></li><li><a href="apply.html">Tell us about your search</a></li><li><a href="contact.html">Contact</a></li></ul></div>
    <div><ul><li><a href="privacy.html">Privacy policy</a></li><li><a href="terms.html">Terms</a></li><li><a href="refunds.html">Refund policy</a></li><li>Email: <a data-mail href="#"></a></li></ul></div>
  </div>
  <div class="legal"><p style="max-width:none"><span data-cfg="legalName"></span>, <span data-cfg="address"></span>.</p><p style="max-width:none;margin-top:6px">We are not an employer or a recruitment agency, and we do not guarantee interviews or job offers.</p></div>
</div></footer>
<script src="assets/site.js"></script>
</body>
</html>
'''
def page(file, title, desc, body, noindex=False):
    robots = '<meta name="robots" content="noindex">\n' if noindex else ''
    open(file, 'w').write(HEAD.format(title=title, desc=desc, robots=robots) + body + FOOT)
import pages
for p in pages.PAGES: page(*p)
print('built', len(pages.PAGES), 'pages')
